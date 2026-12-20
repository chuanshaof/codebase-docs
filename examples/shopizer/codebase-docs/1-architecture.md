# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Shopizer is one Spring Boot 2.5 application (Java 11) built from five Maven modules. Requests flow controller → facade → service → repository → database. Security is JWT-based, with separate customer and admin logins.

## Modules and their roles

- **sm-shop**: the deployable app. `ShopApplication.main` starts it. Holds REST controllers (`store.api.v1`, `store.api.v2`), facades, populators and mappers, security, and `RestErrorHandler`.
- **sm-shop-model**: API objects. Naming is consistent: `Readable*` for responses, `Persistable*` for request bodies.
- **sm-core**: business services (`*ServiceImpl`), Spring Data repositories, and pluggable modules for payment, shipping, file storage (CMS) and email.
- **sm-core-model**: JPA entities such as `Product`, `Order`, `Customer`, `MerchantStore`. Almost all extend `SalesManagerEntity`.
- **sm-core-modules**: shared module contracts and constants (inferred; the digest shows only `constants.Constants` here).

## The request path

1. A controller in `sm-shop` receives the call. The store and language usually arrive as injected `MerchantStore` and `Language` arguments (see `ContentApi.addFolder`).
2. The controller calls a facade, for example `CategoryFacadeImpl` or `facade.OrderFacadeImpl`. Facades convert between API objects and entities.
3. Conversion uses two styles: older `*Populator` classes (`ReadableProductPopulator`) and newer `Mapper` implementations (42 of them, e.g. `ReadableCategoryMapper`).
4. Facades call services in `sm-core`. Most services extend `SalesManagerEntityServiceImpl`, a generic CRUD base over `JpaRepository`.
5. `SalesManagerEntityServiceImpl.save` calls `saveAndFlush`; `create` and `update` both just call `save`.
6. Repositories run JPQL/SQL. Only `ShoppingCartItemRepository.deleteById` is a raw-SQL write; other writes go through JPA saves and cascades.

## Cross-cutting parts

**Security**
- Two JWT paths: `AuthenticateCustomerApi` (customers) and `AuthenticateUserApi` (admins). Both use `JWTTokenUtil.generateToken`.
- Separate providers: `JWTCustomerAuthenticationProvider` and `JWTAdminAuthenticationProvider` check passwords with `PasswordEncoder.matches`.
- URL convention: `/api/v1/auth/**` for logged-in customers, `/api/v1/private/**` for admins (inferred from paths; filter config is not in the digest).
- Role and store checks happen in code, not annotations. Callers use `UserFacadeImpl.authorizedGroup`, `AuthorizationUtils.authorizeUser` or `MerchantStoreApi.validateUserPermission`.
- `FilesController.downloadProduct` is the only method shown using `@PreAuthorize("hasRole('PRODUCTS')")`.

**Transactions**
- `@Transactional` is visible on `ShoppingCartServiceImpl` methods (`getByCode`, `getById`, `deleteShoppingCartItem`). Other boundaries are not shown in the digest.

**Error handling**
- `RestErrorHandler` maps exceptions to JSON `ErrorEntity`: `RestApiException`, `ServiceRuntimeException`, `ConversionRuntimeException` → 400; `ResourceNotFoundException` → 404; `UnauthorizedException` → 401; any other `Exception` → 500.
- `ShopErrorController.handleCatchAllException` serves `/error`.

**Caching**
- `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`.
- `CacheUtils` wraps a Spring `Cache`; `CacheApi.clearCache` evicts a store's entries. Ehcache and Infinispan are on the classpath.

**Validation**
- Bean Validation is a dependency, but explicit checks dominate: `checkIfUserExists`, `*.exists`/`unique` endpoints, `FileNameUtils.validFileName`.

**Events and async work**
- `ProductImageServiceImpl` and `PublishProductAspect` publish product events. `IndexProductEventListener` reloads the product for the search index.
- `@Async` methods send mail: `facade.OrderFacadeImpl.notify`, `facade.CustomerFacadeImpl.notifyNewCustomer`, `EmailTemplatesUtils.sendContactEmail`.
- `ShopApplicationConfiguration.applicationReadyCode` only logs the working directory.

**Integrations**
- Payment: `PaymentModule` implementations (`Stripe3Payment`, `BraintreePayment`, `PayPalRestPayment`, `PayPalExpressCheckoutPayment`, `BeanStreamPayment`, `MoneyOrderPayment`, ...).
- Shipping: `ShippingQuoteModule` implementations (`UPSShippingQuote`, `USPSShippingQuote`, `CustomWeightBasedShippingQuote`, `StorePickupShippingQuote`, ...).
- Module settings are JSON in `MERCHANT_CONFIGURATION`, encrypted with `EncryptionImpl`.
- Files: `FileGet` has S3, GCP, local and Infinispan implementations. Email: `SESEmailSenderImpl` or `DefaultEmailSenderImpl`, with Freemarker templates.
- Search: `SearchServiceImpl` delegates to an OpenSearch `SearchModule`. Drools rules load through `DroolsBeanFactory`.

## Where each feature lives

- **Catalog products (v1)**: `ProductApi` → `ProductCommonFacadeImpl` → `ProductServiceImpl` → `Product`.
- **Catalog products (v2, variants)**: `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi` → `ProductVariant`, `ProductVariation`.
- **Options and attributes**: `ProductAttributeOptionApi` → `ProductOptionFacadeImpl` → `ProductOption`, `ProductOptionValue`, `ProductAttribute`.
- **Inventory and prices**: `ProductInventoryApi`, `ProductPriceApi` → `ProductInventoryFacadeImpl`, `ProductPriceFacadeImpl` → `ProductAvailability`, `ProductPrice`.
- **Categories**: `CategoryApi` → `CategoryFacadeImpl` → `CategoryServiceImpl` → `Category`.
- **Catalogs**: `CatalogApi` → `CatalogFacadeImpl` → `Catalog`, `CatalogCategoryEntry`.
- **Cart**: `ShoppingCartApi` → `facade.ShoppingCartFacadeImpl`, `shoppingCart.ShoppingCartFacadeImpl` → `ShoppingCartServiceImpl` → `ShoppingCart`.
- **Checkout and orders**: `OrderApi`, `OrderTotalApi`, `OrderShippingApi` → `facade.OrderFacadeImpl` → `OrderServiceImpl` → `Order`.
- **Payments**: `OrderPaymentApi`, `PaymentApi` → `PaymentServiceImpl` → `Transaction`, `MerchantConfiguration`.
- **Shipping setup**: `ShippingConfigurationApi`, `ShippingExpeditionApi` → `ShippingServiceImpl`, `ShippingFacadeImpl` → `ShippingOrigin`, `MerchantConfiguration`.
- **Customers**: `CustomerApi`, `AuthenticateCustomerApi`, `ResetCustomerPasswordApi` → `facade.CustomerFacadeImpl`, `customer.CustomerFacadeImpl` → `Customer`.
- **Admin users and security**: `UserApi`, `AuthenticateUserApi`, `SecurityApi` → `UserFacadeImpl` → `User`, `Group`, `Permission`.
- **Stores**: `MerchantStoreApi`, `MarketPlaceApi` → `StoreFacadeImpl` → `MerchantStore`.
- **Content and files**: `ContentApi`, `ContentAdministrationApi`, `FilesController`, `ImagesController` → `ContentFacadeImpl` → `ContentServiceImpl` → `Content`.
- **Taxes**: `TaxClassApi`, `TaxRatesApi` → `TaxClass`, `TaxRate`.
- **Reference data**: `ReferencesApi` → `Country`, `Zone`, `Language`, `Currency`.

## Where the code breaks its own pattern

- Two facades share names: `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`; the same for `CustomerFacadeImpl` and `ShoppingCartFacadeImpl`. Checkout uses both order facades.
- Populators and mappers coexist for the same job.
- Authorization is sometimes checked in the controller, sometimes not at all in the visible call tree (e.g. `ProductApi.create`).
- `SearchToolsApi.contact` handles search indexing; `ProductGroupApi.creteGroup` is misspelled.
- `ContentApi.addFolder` is mapped to `DELETE /content/folder` and has an empty body.
- Some GET endpoints write data (cart reads, shipping quotes); see the risks page.

## Diagram: modules and layers
Boxes are classes by role (count in brackets); arrows are calls between them, found in the code.

```mermaid
flowchart LR
  subgraph mod_sm_core["sm-core"]
    sm_coreservices["services (119)"]
    sm_corerepositories["repositories (81)"]
  end
  subgraph mod_sm_shop["sm-shop"]
    sm_shopcontrollers["controllers (59)"]
    sm_shopservices["services (53)"]
  end
  subgraph mod_sm_shop_model["sm-shop-model"]
    sm_shop_modelservices["services (19)"]
  end
  sm_shopservices -->|318 calls| sm_coreservices
  sm_coreservices -->|261 calls| sm_corerepositories
  sm_shopcontrollers -->|216 calls| sm_shop_modelservices
  sm_shopcontrollers -->|81 calls| sm_shopservices
  sm_shopcontrollers -->|54 calls| sm_coreservices
  sm_shopservices -->|1 calls| sm_shop_modelservices
```
