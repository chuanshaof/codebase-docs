# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [How a request moves through the code](#how-a-request-moves-through-the-code): the big picture of the layers a request passes through, and the modules they sit in
2. [Follow one request: Checkout a cart](#follow-one-request-checkout-a-cart): one real request, class by class, down those layers
3. [Files to open first](#files-to-open-first): where to start reading the code
4. [Each layer in detail](#each-layer-in-detail): what each layer does and where it lives (folded: open it when you need it)
5. [Where each feature lives](#where-each-feature-lives): which classes hold each feature
6. [Shared concerns](#shared-concerns): security, errors, caching and the like, which every feature relies on
7. [Where the code breaks its own pattern](#where-the-code-breaks-its-own-pattern): the exceptions to all of the above

**Summary.** A layered Spring Boot app split into Maven modules. A request hits a REST controller in `sm-shop`, which calls a facade. The facade converts API models with mappers or populators and calls services in `sm-core`. Services use Spring Data repositories over JPA entities from `sm-core-model`, and pluggable modules for payment, shipping, files and search.

## How a request moves through the code
Each box is one kind of class (how many in brackets), grouped by build module; arrows are calls found in the code.

```mermaid
flowchart TD
  IN(["incoming requests"])
  subgraph mod_sm_core["sm-core"]
    sm_coreservices["services (60): business logic"]
    sm_corerepositories["repositories (81): read and write tables"]
  end
  subgraph mod_sm_shop["sm-shop"]
    sm_shopcontrollers["controllers (59): take requests"]
    sm_shopservices["services (40): business logic"]
  end
  IN --> sm_shopcontrollers
  sm_shopservices --> sm_coreservices
  sm_shopcontrollers --> sm_shopservices
  sm_coreservices --> sm_corerepositories
  sm_shopcontrollers --> sm_coreservices
  DB[("database: H2, MySQL")]
  sm_corerepositories --> DB
```

- **`sm-core`:** business services, repositories, integration modules (payment, shipping, CMS, search, email).
- **`sm-shop`:** the runnable app: REST controllers, facades, mappers, populators, security, configuration.

## Follow one request: Checkout a cart
`POST /api/v1/auth/cart/{code}/checkout` as it moves down the boxes above, one class per box (traced from the code; the whole flow is in [flows](3-flows.md)).

1. **Take requests** (controller, sm-shop): `OrderApi`
2. **Business logic** (service, sm-shop): `facade.OrderFacadeImpl`
3. **Business logic** (service, sm-core): `OrderServiceImpl`
4. **Database**: writes `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, `ORDERS`, `ORDER_ATTRIBUTE`, `ORDER_PRODUCT`, `ORDER_PRODUCT_ATTRIBUTE` +8

## Files to open first
Open these to get your bearings before reading further:
1. **`ShopApplication.java`** (sm-shop): the application entry point.
2. **`application.properties`** (sm-shop): port, schema, actuator and logging settings.
3. **`OrderFacadeImpl.java`** (sm-shop): checkout, shipping and order logic meet here.
4. **`SalesManagerEntityServiceImpl.java`** (sm-core): base save, delete and lookup every service inherits.

## Each layer in detail
<details><summary>Show the text (153 words)</summary>

Controllers live in `sm-shop` under `com.salesmanager.shop.store.api.v1` and `v2`, plus a few older ones like `FilesController`, `ImagesController` and `SystemRESTController`. Public paths start with `/api/v1`; admin paths contain `/private`; logged-in customer paths contain `/auth`.

Controllers receive the current `MerchantStore` and `Language` as hidden parameters (`@ApiIgnore`), so every call is scoped to one store (inferred: resolved from the `store` and `lang` request parameters).

Facades such as `facade.OrderFacadeImpl`, `facade.ShoppingCartFacadeImpl`, `CategoryFacadeImpl` and `ProductCommonFacadeImpl` hold most application logic. They check permissions, convert `Persistable*` input into entities and entities into `Readable*` output. Two facade generations coexist: `facade.CustomerFacadeImpl` and `customer.CustomerFacadeImpl`, `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`.

Services in `sm-core` (`OrderServiceImpl`, `ShoppingCartServiceImpl`, `PaymentServiceImpl`, `ShippingServiceImpl`) mostly extend `SalesManagerEntityServiceImpl`. That base class wraps a `JpaRepository`: `save` calls `saveAndFlush`, `delete` calls `repository.delete`.

Repositories such as `CustomerRepository` and `ShoppingCartRepository` use JPQL queries plus some custom `*RepositoryImpl` classes.

Integrations sit behind interfaces: `PaymentModule`, `ShippingQuoteModule`, `FileGet` and `SearchModule`. Their per-store settings are stored as encrypted JSON in `MERCHANT_CONFIGURATION`, read by `ConfigurationModulesLoader.loadIntegrationConfigurations`.

</details>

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

## Shared concerns
Handled once for the whole app, not in each feature:
- **Security:** JWT tokens from `JWTTokenUtil`; separate admin and customer providers (`JWTAdminAuthenticationProvider`, `JWTCustomerAuthenticationProvider`); passwords via Spring `PasswordEncoder`.
- **Authorization:** checked in code per endpoint through `AuthorizationUtils.authorizeUser` and `UserFacadeImpl.authorizedGroup`; `FilesController.downloadProduct` uses `@PreAuthorize`.
- **Transactions:** `@Transactional` on `ShoppingCartServiceImpl` methods; elsewhere each `SalesManagerEntityServiceImpl.save` flushes immediately.
- **Error handling:** `RestErrorHandler` maps exception types to HTTP status and an `ErrorEntity`; `ShopErrorController` handles `/error`.
- **Caching:** `CacheUtils` wraps a Spring `Cache`; `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`; `CacheApi.clearCache` evicts per store.
- **Events:** `ProductImageServiceImpl` and `PublishProductAspect` publish product events; `IndexProductEventListener` refreshes the product for search indexing.
- **Async:** `facade.OrderFacadeImpl.notify`, `EmailTemplatesUtils.sendContactEmail` and `customer.CustomerFacadeImpl.resetPasswordRequest` run with `@Async`.
- **Secrets:** payment and shipping module settings are encrypted with `EncryptionImpl` before saving.

## Where the code breaks its own pattern
- `FilesController`, `ImagesController`, `SystemRESTController` and `StoreContactRESTController` sit outside the versioned `store.api` packages.
- `FilesController.downloadProduct` uses `@PreAuthorize`; most other endpoints check roles in code through `AuthorizationUtils`.
- `MerchantStoreApi.validateUserPermission` does its own store check, with a TODO saying Spring Security should be used.
- Two facade generations exist for customers and orders (`facade.*` and `customer.*` / `order.*` packages).
- Converters are split between older populators (`ReadableProductPopulator`) and newer `Mapper` classes (`ReadableProductMapper`).
- `ShoppingCartServiceImpl` uses `@Transactional`; most other services rely on per-save flushing.
- `ProductImageApi.deleteImage` and `ProductApi.changeProductOrder` call the generic `SalesManagerEntityService` directly, skipping a facade.
- `SearchToolsApi.contact` is the method name for the search re-index endpoint.
