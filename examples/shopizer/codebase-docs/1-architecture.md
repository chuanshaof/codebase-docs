# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [How a request moves through the code](#how-a-request-moves-through-the-code): the big picture: the layers a request passes through, the modules they sit in, and one real request
2. [Each layer in detail](#each-layer-in-detail): how the layers stack, what each does, and the rule to know there
3. [Shared concerns](#shared-concerns): security, errors, caching and the like, which every feature relies on
4. [Where each feature lives](#where-each-feature-lives): which classes hold each feature
5. [Files to open first](#files-to-open-first): where to start reading the code

**Summary.** A request hits a controller in `sm-shop`, which receives the resolved `MerchantStore` and `Language`. The controller calls a facade. The facade converts input with mappers or populators, calls `sm-core` services, and converts results to `Readable*` models. Services use Spring Data repositories and plug-in modules for payment, shipping, files, mail and search.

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

- **`sm-core`:** business services, Spring Data repositories, payment, shipping and CMS integration modules.
- **`sm-shop`:** the Spring Boot app: controllers, facades, mappers, populators, security, email utilities.

**One real request: what each layer hands the next** (Logged-in customer checkout; types from the code, every step in [flows](3-flows.md)):

```mermaid
%%{init: {'sequence': {'mirrorActors': false}}}%%
sequenceDiagram
  participant U as caller
  participant P0 as OrderApi (controller, sm-shop)
  participant P1 as facade.OrderFacadeImpl (service, sm-shop)
  participant P2 as OrderServiceImpl (service, sm-core)
  participant DB as database
  U->>P0: POST /api/v1/cart/{code}/checkout + PersistableAnonymousOrder (API model), ...
  P0->>P1: processOrder(PersistableOrder (API model), Customer (entity), ...)
  P1->>P2: processOrder(Order (entity), Customer (entity), ...)
  P2->>DB: writes CUSTOMER, CUSTOMER_ATTRIBUTE, MERCHANT_LOG, ORDERS, ...
  P2-->>P1: Order (entity)
  P1-->>P0: Order (entity)
  P0-->>U: ReadableOrderConfirmation (API model)
```

## Each layer in detail
Top to bottom, the way a request goes down through them:

```mermaid
flowchart TD
  L0["Controllers<br/>e.g. OrderApi"]
  L1["Legacy controllers<br/>e.g. facade.OrderFacadeImpl"]
  L2["Services<br/>e.g. OrderServiceImpl"]
  L3["Repositories"]
  L4["Entities"]
  L0 --> L1
  L1 --> L2
  L2 --> L3
  L3 --> L4
  subgraph SIDE["used along the way"]
    direction TB
    S0["Facades"]
    S1["Mappers and populators"]
    S2["Integration modules"]
  end
```

1. **Controllers** (`OrderApi`): `com.salesmanager.shop.store.api.v1`/`v2`. `/private` means admin, `/auth` means logged-in customer (inferred). `MerchantStore` and `Language` arrive as hidden `store`/`lang` parameters.
2. **Legacy controllers** (`facade.OrderFacadeImpl`): `store.api.v0` and `FilesController`/`ImagesController`. They return `AjaxResponse` or bytes and handle errors themselves, not through `RestErrorHandler`.
3. **Services** (`OrderServiceImpl`): `sm-core` `core.business.services`, most extending `SalesManagerEntityServiceImpl`. Nearly every query takes a `MerchantStore`; forgetting it leaks data across stores.
4. **Repositories**: Spring Data interfaces plus `*RepositoryImpl` classes with hand-written queries. Many entities have a second `Pageable*Repository` for paged lists.
5. **Entities**: `sm-core-model`. Most own an `AuditSection` and a `MerchantStore`; texts live in `*Description` entities per `Language`.

**Used along the way:**

- **Facades:** two packages with same-named classes, e.g. `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`. Check which interface a controller injects before editing.
- **Mappers and populators:** turn `Persistable*` into entities and entities into `Readable*`. Several look up the database and throw `ConversionException` for bad codes.
- **Integration modules:** `PaymentModule` and `ShippingQuoteModule` implementations, chosen by module code. Per-store settings are JSON, encrypted, in `MERCHANT_CONFIGURATION`.

## Shared concerns
Handled once for the whole app, not in each feature:

| Concern | How it's done |
|---|---|
| Security | JWT tokens from `JWTTokenUtil`; some controllers also check groups through `UserFacadeImpl.authorizedGroup` or `AuthorizationUtils.authorizeUser`. |
| Transactions | `@Transactional` appears only on `ShoppingCartServiceImpl` methods in the digest; elsewhere boundaries are not visible. |
| Error handling | `RestErrorHandler` maps exceptions to JSON `ErrorEntity`: 400 for runtime/conversion, 401 unauthorized, 404 not found, else 500. |
| Caching | Spring Cache through `CacheUtils`; `@Cacheable` on country and language lookups; `CacheApi.clearCache` evicts per store. |
| Validation | `@Valid` on request bodies, plus `Validate.notNull` checks in facades, mappers and services. |
| Async and events | Emails sent from `@Async` methods in `EmailTemplatesUtils`; product image events published by `ProductImageServiceImpl` and `PublishProductAspect`. |
| Secrets | Module configurations are encrypted and decrypted by `EncryptionImpl` before storing in merchant configuration. |
| Localisation | Labels come from `LabelUtils`; entity texts are per-language description rows. |

## Where each feature lives
| Feature | API | Logic | Entity | Other |
|---|---|---|---|---|
| Products v1 | `ProductApi` | `ProductCommonFacadeImpl`, `PersistableProductMapper`, `ProductServiceImpl` | `Product` |  |
| Products v2 and variants | `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi` | `PersistableProductVariantMapper` | `ProductVariant` |  |
| Options and attributes | `ProductAttributeOptionApi` | `ProductOptionFacadeImpl`, `PersistableProductAttributeMapper` | `ProductAttribute` |  |
| Inventory and prices | `ProductInventoryApi`, `ProductPriceApi` | `PersistableInventoryMapper` | `ProductAvailability`, `ProductPrice` |  |
| Categories and catalogs | `CategoryApi`, `CatalogApi` | `CategoryFacadeImpl`, `CategoryServiceImpl` | `Category`, `Catalog` |  |
| Cart | `ShoppingCartApi` | `facade.ShoppingCartFacadeImpl`, `ReadableShoppingCartMapper`, `ShoppingCartServiceImpl` | `ShoppingCart` |  |
| Checkout and orders | `OrderApi` | `facade.OrderFacadeImpl`, `OrderServiceImpl` | `Order` |  |
| Payments | `OrderPaymentApi`, `PaymentApi` | `PaymentServiceImpl` | `Transaction` | `PaymentModule` |
| Shipping | `OrderShippingApi`, `ShippingConfigurationApi` | `ShippingFacadeImpl`, `ShippingServiceImpl` | `Quote` |  |
| Taxes | `TaxClassApi`, `TaxRatesApi` | `TaxServiceImpl` | `TaxClass`, `TaxRate` |  |
| Customers and auth | `CustomerApi`, `AuthenticateCustomerApi` | `facade.CustomerFacadeImpl`, `CustomerServiceImpl` | `Customer` |  |
| Admin users and security | `UserApi`, `AuthenticateUserApi`, `SecurityApi` | `UserFacadeImpl` | `User`, `Group` |  |
| Stores | `MerchantStoreApi` | `StoreFacadeImpl` | `MerchantStore`, `MerchantConfiguration` |  |
| Content | `ContentApi`, `ContentAdministrationApi` | `ContentFacadeImpl`, `ContentServiceImpl` | `Content` |  |
| Reviews and marketing | `ProductReviewApi`, `CustomerReviewApi`, `OptinApi`, `CustomerNewsletterApi` |  | `ProductReview`, `Optin` |  |

## Files to open first
Open these to get your bearings in the code:

1. **`OrderApi.java`** (sm-shop): both checkout entry points and order admin.
2. **`OrderFacadeImpl.java`** (sm-shop): checkout orchestration, totals check, shipping and notifications.
3. **`OrderServiceImpl.java`** (sm-core): payment, order save and inventory decrement.
4. **`SalesManagerEntityServiceImpl.java`** (sm-core): generic CRUD base behind most services.
