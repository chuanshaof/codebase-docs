# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**Summary.** The code is layered across five Maven modules. A request reaches a REST controller in `sm-shop`, which calls a facade. The facade calls core services in `sm-core`, which use Spring Data repositories over JPA entities from `sm-core-model`. Mappers and populators turn entities into API objects from `sm-shop-model`. Payment, shipping, storage and search are pluggable modules.

## Start in the code
1. **`ShopApplication.java`** (sm-shop): the app entry point.
2. **`application.properties`** (sm-shop): ports, logging, schema and actuator settings.
3. **`OrderFacadeImpl.java`** (sm-shop): the checkout and order logic.
4. **`SalesManagerEntityServiceImpl.java`** (sm-core): the base service every entity service extends.

## Layers and request path
`sm-shop` holds the Spring Boot app, started by `ShopApplication.main`. REST controllers live under `com.salesmanager.shop.store.api.v1` and `v2`, for example `OrderApi`, `ProductApi` and `ProductApiV2`. Paths under `/api/v1/private` are for store staff. Paths under `/api/v1/auth` are for logged-in customers. Other `/api/v1` paths are public.

Controllers call facades, such as `CategoryFacadeImpl`, `ContentFacadeImpl` and `ProductCommonFacadeImpl`. Facades check input, load entities through services and convert results. Conversion uses mappers like `ReadableCategoryMapper` or older populators like `ReadableProductPopulator`.

`sm-core` holds the services, such as `OrderServiceImpl`, `PaymentServiceImpl`, `ShippingServiceImpl` and `ShoppingCartServiceImpl`. Most extend `SalesManagerEntityServiceImpl`, which wraps a `JpaRepository` with save, delete and lookup methods. Repositories such as `CustomerRepository` and `ShoppingCartRepository` run JPQL queries.

`sm-core` also holds pluggable modules. `PaymentModule` has implementations like `Stripe3Payment` and `BraintreePayment`. `ShippingQuoteModule` has `UPSShippingQuote`, `USPSShippingQuote` and rule-based ones. `FileGet` reads files from local disk, Infinispan, S3 or GCP. Per-store module settings are stored encrypted in `MERCHANT_CONFIGURATION`.

`sm-core-model` holds the JPA entities, such as `Product`, `Order`, `Customer` and `MerchantStore`. Text in several languages sits in separate description entities, such as `ProductDescription`.

A typical write: `OrderApi.checkout` calls `OrderFacadeImpl.processOrder`, which calls `OrderServiceImpl.processOrder`, which saves through repositories. Errors bubble up to `RestErrorHandler`, which turns them into JSON error bodies.

## Cross-cutting parts
- **Security:** `JWTTokenUtil` issues and refreshes tokens; `JWTAdminAuthenticationProvider` and `JWTCustomerAuthenticationProvider` authenticate admins and customers separately; `PasswordEncoder` hashes passwords.
- **Authorization:** controllers call `AuthorizationUtils.authorizeUser` or `UserFacadeImpl.authorizedGroup` by hand; `FilesController.downloadProduct` uses `@PreAuthorize`. Superadmins skip the store check.
- **Transactions:** `ShoppingCartServiceImpl` methods are `@Transactional`; `SalesManagerEntityServiceImpl.save` calls `saveAndFlush`. Other transaction boundaries are not visible in the digest.
- **Error handling:** `RestErrorHandler` maps `ResourceNotFoundException` to 404, `UnauthorizedException` to 401, `ServiceRuntimeException` to 400 and other exceptions to 500. `ShopErrorController` handles `/error`.
- **Caching:** `CacheUtils` wraps Spring `Cache`; `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode` are `@Cacheable`; `CacheApi.clearCache` evicts a store's entries.
- **Events and async:** `PublishProductAspect` and `ProductImageServiceImpl` publish product events; `IndexProductEventListener` reloads the product for search indexing. Emails go out through `@Async` methods like `EmailTemplatesUtils.sendContactEmail`.
- **Secrets:** `EncryptionImpl` encrypts payment and shipping module keys before they are saved in `MERCHANT_CONFIGURATION`.
- **Localisation:** `LabelUtils.getMessage` reads message bundles; entity text is stored per `Language` in description tables.

## Where each feature lives
- **Stores and marketplace:** `MerchantStoreApi`, `MarketPlaceApi`, `StoreFacadeImpl`, `MerchantStoreServiceImpl`, `MerchantStore`.
- **Catalog products (v1):** `ProductApi`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`.
- **Products v2 and variants:** `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`.
- **Options and attributes:** `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOptionServiceImpl`, `ProductAttribute`.
- **Inventory and prices:** `ProductInventoryApi`, `ProductPriceApi`, `ProductInventoryFacadeImpl`, `ProductPriceFacadeImpl`, `ProductAvailability`, `ProductPrice`.
- **Categories and catalogs:** `CategoryApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `CatalogApi`, `CatalogFacadeImpl`, `Category`.
- **Cart:** `ShoppingCartApi`, `ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`.
- **Checkout and orders:** `OrderApi`, `OrderFacadeImpl`, `OrderServiceImpl`, `Order`.
- **Payments:** `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `PaymentModule`, `Transaction`.
- **Shipping:** `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingExpeditionApi`, `ShippingServiceImpl`, `ShippingQuoteModule`.
- **Customers and auth:** `CustomerApi`, `AuthenticateCustomerApi`, `CustomerFacadeImpl`, `CustomerServiceImpl`, `Customer`.
- **Admin users and security:** `UserApi`, `AuthenticateUserApi`, `SecurityApi`, `UserFacadeImpl`, `User`, `Group`.
- **Content and files:** `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`.
- **Tax:** `TaxClassApi`, `TaxRatesApi`, `TaxClass`, `TaxRate`.
- **Search:** `SearchApi`, `SearchToolsApi`, `SearchServiceImpl`.

## Where the code breaks its own pattern
- Two facade sets share class names: `OrderFacadeImpl`, `CustomerFacadeImpl` and `ShoppingCartFacadeImpl` each exist in an older `facade` package and a newer `v1` package.
- Mappers and populators do the same job side by side, for example `ReadableProductMapper` and `ReadableProductPopulator`.
- Some controllers skip the facade and call services directly, such as `OrderApi.checkout`, `PaymentApi.configure` and `ProductImageApi.uploadImage`.
- Authorization checks differ per controller: `AuthorizationUtils`, `UserFacadeImpl.authorizedGroup`, or the private `MerchantStoreApi.validateUserPermission`.
- `ContentApi.addFolder` is mapped to `DELETE /api/v1/content/folder`, returns 201 and has an empty body.
- `SearchToolsApi.contact` actually triggers search indexing; the method name looks copied.
- Older controllers under `/services`, `SystemRESTController` and `StoreContactRESTController`, sit beside the `/api/v1` controllers.
- Version 1 and version 2 product APIs coexist; `ProductCommonFacadeImpl` notes that version 2 recommends product variants.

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
