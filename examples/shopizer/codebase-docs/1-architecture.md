# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**Summary.** A layered Spring Boot app split into Maven modules. A request hits a REST controller in `sm-shop`, which calls a facade. The facade converts API models with mappers or populators and calls services in `sm-core`. Services use Spring Data repositories over JPA entities from `sm-core-model`, and pluggable modules for payment, shipping, files and search.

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

## Start in the code
1. **`ShopApplication.java`** (sm-shop): the application entry point.
2. **`application.properties`** (sm-shop): port, schema, actuator and logging settings.
3. **`OrderFacadeImpl.java`** (sm-shop): checkout, shipping and order logic meet here.
4. **`SalesManagerEntityServiceImpl.java`** (sm-core): base save, delete and lookup every service inherits.

## Layers and request path
Controllers live in `sm-shop` under `com.salesmanager.shop.store.api.v1` and `v2`, plus a few older ones like `FilesController`, `ImagesController` and `SystemRESTController`. Public paths start with `/api/v1`; admin paths contain `/private`; logged-in customer paths contain `/auth`.

Controllers receive the current `MerchantStore` and `Language` as hidden parameters (`@ApiIgnore`), so every call is scoped to one store (inferred: resolved from the `store` and `lang` request parameters).

Facades such as `facade.OrderFacadeImpl`, `facade.ShoppingCartFacadeImpl`, `CategoryFacadeImpl` and `ProductCommonFacadeImpl` hold most application logic. They check permissions, convert `Persistable*` input into entities and entities into `Readable*` output. Two facade generations coexist: `facade.CustomerFacadeImpl` and `customer.CustomerFacadeImpl`, `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`.

Services in `sm-core` (`OrderServiceImpl`, `ShoppingCartServiceImpl`, `PaymentServiceImpl`, `ShippingServiceImpl`) mostly extend `SalesManagerEntityServiceImpl`. That base class wraps a `JpaRepository`: `save` calls `saveAndFlush`, `delete` calls `repository.delete`.

Repositories such as `CustomerRepository` and `ShoppingCartRepository` use JPQL queries plus some custom `*RepositoryImpl` classes.

Integrations sit behind interfaces: `PaymentModule`, `ShippingQuoteModule`, `FileGet` and `SearchModule`. Their per-store settings are stored as encrypted JSON in `MERCHANT_CONFIGURATION`, read by `ConfigurationModulesLoader.loadIntegrationConfigurations`.

## Cross-cutting parts
- **Security:** JWT tokens from `JWTTokenUtil`; separate admin and customer providers (`JWTAdminAuthenticationProvider`, `JWTCustomerAuthenticationProvider`); passwords via Spring `PasswordEncoder`.
- **Authorization:** checked in code per endpoint through `AuthorizationUtils.authorizeUser` and `UserFacadeImpl.authorizedGroup`; `FilesController.downloadProduct` uses `@PreAuthorize`.
- **Transactions:** `@Transactional` on `ShoppingCartServiceImpl` methods; elsewhere each `SalesManagerEntityServiceImpl.save` flushes immediately.
- **Error handling:** `RestErrorHandler` maps exception types to HTTP status and an `ErrorEntity`; `ShopErrorController` handles `/error`.
- **Caching:** `CacheUtils` wraps a Spring `Cache`; `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`; `CacheApi.clearCache` evicts per store.
- **Events:** `ProductImageServiceImpl` and `PublishProductAspect` publish product events; `IndexProductEventListener` refreshes the product for search indexing.
- **Async:** `facade.OrderFacadeImpl.notify`, `EmailTemplatesUtils.sendContactEmail` and `customer.CustomerFacadeImpl.resetPasswordRequest` run with `@Async`.
- **Secrets:** payment and shipping module settings are encrypted with `EncryptionImpl` before saving.

## Where each feature lives
| Feature | API | Logic | Entity |
|---|---|---|---|
| Stores and marketplace | `MerchantStoreApi`, `MarketPlaceApi` | `StoreFacadeImpl`, `MerchantStoreServiceImpl` | `MerchantStore` |
| Products v1 | `ProductApi` | `ProductCommonFacadeImpl`, `ProductServiceImpl` | `Product` |
| Products v2 and variants | `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi` |  | `ProductVariant` |
| Options and attributes | `ProductAttributeOptionApi` | `ProductOptionFacadeImpl` | `ProductOption`, `ProductAttribute` |
| Inventory and prices | `ProductInventoryApi`, `ProductPriceApi` | `ProductInventoryFacadeImpl` | `ProductAvailability`, `ProductPrice` |
| Categories and catalogs | `CategoryApi`, `CatalogApi` | `CategoryFacadeImpl`, `CatalogFacadeImpl` | `Category`, `Catalog` |
| Shopping cart | `ShoppingCartApi` | `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl` | `ShoppingCart` |
| Checkout and orders | `OrderApi` | `facade.OrderFacadeImpl`, `OrderServiceImpl` | `Order` |
| Payments | `OrderPaymentApi`, `PaymentApi` | `PaymentServiceImpl` | `Transaction` |
| Shipping | `OrderShippingApi`, `ShippingConfigurationApi` | `ShippingServiceImpl`, `ShippingQuoteServiceImpl` | `Quote` |
| Customers | `CustomerApi`, `AuthenticateCustomerApi` | `facade.CustomerFacadeImpl`, `CustomerServiceImpl` | `Customer` |
| Admin users and security | `UserApi`, `AuthenticateUserApi`, `SecurityApi` | `UserFacadeImpl` | `User`, `Group` |
| Content and files | `ContentApi`, `ContentAdministrationApi` | `ContentFacadeImpl`, `ContentServiceImpl` | `Content` |
| Tax | `TaxClassApi`, `TaxRatesApi` |  | `TaxClass`, `TaxRate` |
| Search | `SearchApi`, `SearchToolsApi` | `SearchServiceImpl` |  |

## Where the code breaks its own pattern
- `FilesController`, `ImagesController`, `SystemRESTController` and `StoreContactRESTController` sit outside the versioned `store.api` packages.
- `FilesController.downloadProduct` uses `@PreAuthorize`; most other endpoints check roles in code through `AuthorizationUtils`.
- `MerchantStoreApi.validateUserPermission` does its own store check, with a TODO saying Spring Security should be used.
- Two facade generations exist for customers and orders (`facade.*` and `customer.*` / `order.*` packages).
- Converters are split between older populators (`ReadableProductPopulator`) and newer `Mapper` classes (`ReadableProductMapper`).
- `ShoppingCartServiceImpl` uses `@Transactional`; most other services rely on per-save flushing.
- `ProductImageApi.deleteImage` and `ProductApi.changeProductOrder` call the generic `SalesManagerEntityService` directly, skipping a facade.
- `SearchToolsApi.contact` is the method name for the search re-index endpoint.
