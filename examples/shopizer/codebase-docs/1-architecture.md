# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**Summary.** A layered Maven build. REST controllers in `sm-shop` call facades. Facades convert API models with mappers or populators and call services in `sm-core`. Services extend `SalesManagerEntityServiceImpl` and use Spring Data repositories over JPA entities from `sm-core-model`. Integrations sit behind module interfaces such as `PaymentModule`, `ShippingQuoteModule` and `FileGet`.

## Start in the code
1. **`ShopApplication.java`** (sm-shop): application entry point.
2. **`application.properties`** (sm-shop): ports, logging, actuator and upload settings.
3. **`OrderFacadeImpl.java`** (sm-shop): checkout and order logic hub.
4. **`SalesManagerEntityServiceImpl.java`** (sm-core): base service every entity service extends.

## Layers and request path
The app starts in `ShopApplication.main`. `sm-shop` holds the web layer: controllers such as `OrderApi`, `ProductApi` and `CustomerApi` under `/api/v1` and `/api/v2`. Public paths serve shoppers; `/private` paths serve admins; `/auth` paths need a logged-in customer.

Controllers stay thin. They resolve the store and language, then call a facade, for example `facade.OrderFacadeImpl`, `ProductCommonFacadeImpl` or `ContentFacadeImpl`. Facades check users with `UserFacadeImpl` or `AuthorizationUtils`, convert request objects to entities with mappers like `PersistableProductMapper` or populators like `PersistableOrderApiPopulator`, and call services.

`sm-core` holds the business layer. Services like `OrderServiceImpl`, `ShoppingCartServiceImpl`, `PaymentServiceImpl` and `ShippingServiceImpl` hold rules and totals. Most extend `SalesManagerEntityServiceImpl`, which wraps a `JpaRepository` with `save`, `update`, `delete` and `getById`. Repositories such as `CustomerRepository` and `ShoppingCartRepository` run JPQL queries.

Integrations are pluggable modules in `sm-core`. `PaymentModule` has implementations like `BraintreePayment` and `Stripe3Payment`. `ShippingQuoteModule` has `UPSShippingQuote` and `USPSShippingQuote`. File storage uses `S3StaticContentAssetsManagerImpl`, `GCPStaticContentAssetsManagerImpl` or local managers. Module settings are stored as encrypted JSON in `MERCHANT_CONFIGURATION`.

Responses go back through readable mappers or populators such as `ReadableShoppingCartMapper` and `ReadableOrderPopulator`. Errors are turned into JSON by `RestErrorHandler`.

## Cross-cutting parts
- **Security:** JWT tokens from `JWTTokenUtil`, Spring Security `AuthenticationManager`, and checks in `UserFacadeImpl.authorizedGroup`, `AuthorizationUtils.authorizeUser` and `@PreAuthorize` on `FilesController.downloadProduct`.
- **Transactions:** `@Transactional` on cart service methods such as `ShoppingCartServiceImpl.getByCode`; `SalesManagerEntityServiceImpl.save` calls `saveAndFlush`.
- **Error handling:** `RestErrorHandler` maps `ResourceNotFoundException` to 404, `UnauthorizedException` to 401, runtime and conversion errors to 400, others to 500.
- **Caching:** `CacheUtils` wraps a Spring `Cache`; `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`; `CacheApi.clearCache` evicts.
- **Events:** `ApplicationEventPublisher` used by `ProductImageServiceImpl` and `PublishProductAspect`; `IndexProductEventListener` reloads products for search indexing.
- **Async:** `facade.OrderFacadeImpl.notify`, `EmailTemplatesUtils.sendContactEmail` and `customer.CustomerFacadeImpl.resetPasswordRequest` run `@Async`.
- **Encryption:** `EncryptionImpl.encrypt` and `EncryptionImpl.decrypt` protect payment and shipping module settings.
- **Validation:** `FileNameUtils.validFileName` checks uploads; `CredentialsServiceImpl.validateCredentials` checks guest checkout passwords.

## Where each feature lives
- **Catalog products:** `ProductApi`, `ProductApiV2`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`.
- **Product options and attributes:** `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOptionServiceImpl`, `ProductAttribute`.
- **Variants:** `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`, `ProductVariation`.
- **Inventory and prices:** `ProductInventoryApi`, `ProductPriceApi`, `ProductInventoryFacadeImpl`, `ProductPriceFacadeImpl`, `ProductAvailability`, `ProductPrice`.
- **Categories:** `CategoryApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `Category`.
- **Cart:** `ShoppingCartApi`, `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`.
- **Checkout and orders:** `OrderApi`, `facade.OrderFacadeImpl`, `OrderServiceImpl`, `Order`.
- **Payments:** `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `PaymentModule`, `Transaction`.
- **Shipping:** `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingServiceImpl`, `ShippingQuoteModule`, `Quote`.
- **Customers:** `CustomerApi`, `AuthenticateCustomerApi`, `facade.CustomerFacadeImpl`, `CustomerServiceImpl`, `Customer`.
- **Admin users and security:** `UserApi`, `AuthenticateUserApi`, `SecurityApi`, `UserFacadeImpl`, `User`, `Group`.
- **Stores:** `MerchantStoreApi`, `MarketPlaceApi`, `StoreFacadeImpl`, `MerchantStoreServiceImpl`, `MerchantStore`.
- **Content and files:** `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`.
- **Taxes:** `TaxClassApi`, `TaxRatesApi`, `TaxClass`, `TaxRate`.
- **Search:** `SearchApi`, `SearchToolsApi`, `SearchServiceImpl`.

## Where the code breaks its own pattern
- `MerchantStoreApi.validateUserPermission` checks store access by hand; its own TODO says Spring Security should be used.
- `OrderApi.updateOrderStatus` calls `OrderServiceImpl.getOrder` directly from the controller, skipping the facade.
- `ProductImageApi.uploadImage` and `ProductImageApi.deleteImage` call services directly instead of a facade.
- Two customer facades coexist: `facade.CustomerFacadeImpl` and `customer.CustomerFacadeImpl`; same for order and cart facades.
- Conversion mixes old populators (`ReadableProductPopulator`, `PersistableOrderApiPopulator`) with newer mappers (`ReadableProductMapper`, `ReadableCategoryMapper`).
- `SystemRESTController` and `StoreContactRESTController` use an older `/services` path style.
- `DefaultController.version` builds JSON by string concatenation instead of returning an object.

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
