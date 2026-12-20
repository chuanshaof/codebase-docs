# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [How a request moves through the code](#how-a-request-moves-through-the-code): the big picture: the layers a request passes through, the modules they sit in, and one real request
2. [Each layer in detail](#each-layer-in-detail): how the layers stack, what each does, and the rule to know there
3. [Shared concerns](#shared-concerns): security, errors, caching and the like, which every feature relies on
4. [Where each feature lives](#where-each-feature-lives): which classes hold each feature
5. [Files to open first](#files-to-open-first): where to start reading the code

**Summary.** Five Maven modules split entities, core business logic, API models and the web app. A request reaches a controller in `sm-shop`, which receives the store and language, calls a facade, which calls `sm-core` services. Services extend a generic base over Spring Data repositories. Mappers or populators turn entities into Readable API objects.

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

- **`sm-core`:** business services, repositories, file storage backends, payment and shipping integrations.
- **`sm-shop`:** the Spring Boot app: controllers, facades, mappers, populators, security and email utilities.

**One real request: what each layer hands the next** (Checkout as a logged-in customer; types from the code, every step in [flows](3-flows.md)):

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
  P2->>DB: writes CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS, ORDER_ATTRIBUTE, ...
  P2-->>P1: Order (entity)
  P1-->>P0: Order (entity)
  P0-->>U: ReadableOrderConfirmation (API model)
```

## Each layer in detail
Top to bottom, the way a request goes down through them:

```mermaid
flowchart TD
  L0["Controllers<br/>e.g. OrderApi"]
  L1["Facades<br/>e.g. facade.OrderFacadeImpl"]
  L2["Services<br/>e.g. OrderServiceImpl"]
  L3["Repositories"]
  L4["Entities"]
  L0 --> L1
  L1 --> L2
  L2 --> L3
  L3 --> L4
  subgraph SIDE["used along the way"]
    direction TB
    S0["Mappers and populators"]
    S1["Integration modules"]
    S2["File storage"]
  end
```

1. **Controllers** (`OrderApi`): REST endpoints in `com.salesmanager.shop.store.api.v1` and `v2`. Paths with `/private/` are admin, `/auth/` need a logged-in customer, the rest are public.
2. **Facades** (`facade.OrderFacadeImpl`): in `sm-shop`, they orchestrate services and convert models. Two generations share names, such as `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`; check the package before editing.
3. **Services** (`OrderServiceImpl`): business logic in `sm-core` under `com.salesmanager.core.business.services`. Most extend `SalesManagerEntityServiceImpl`, whose `save` calls `saveAndFlush` at once.
4. **Repositories**: Spring Data JPA in `sm-core`, many with JPQL queries. Most lookups take a `MerchantStore`, which scopes the data a call sees.
5. **Entities**: JPA classes in `sm-core-model`. Text lives in separate per-language description tables, such as `PRODUCT_DESCRIPTION`.

**Used along the way:**

- **Mappers and populators:** in `sm-shop`, they convert entities to Readable models and back. Populators need setters such as `setimageUtils` called first, or validation fails.
- **Integration modules:** payment and shipping providers in `sm-core`. Their per-store settings are stored encrypted, as JSON, in `MERCHANT_CONFIGURATION`.
- **File storage:** one content interface with S3, GCP, Infinispan and local implementations in `modules.cms`. Which backend runs is chosen by configuration (inferred).

## Shared concerns
Handled once for the whole app, not in each feature:

| Concern | How it's done |
|---|---|
| Security | JWT tokens issued and refreshed by `JWTTokenUtil`; separate admin and customer authentication providers. |
| Authorization | Admin calls check group, then store ownership, in `AuthorizationUtils`; some controllers check by hand, like `MerchantStoreApi`. |
| Error handling | `RestErrorHandler` turns exceptions into a JSON error with status 400, 401, 404 or 500. |
| Transactions | Cart service reads are transactional; the generic `SalesManagerEntityServiceImpl.save` flushes immediately on every save. |
| Caching | `CacheUtils` wraps the Spring cache; country and language lookups are cached; `CacheApi` clears a store's entries. |
| Events | Product changes publish Spring events from `PublishProductAspect`; `IndexProductEventListener` updates the search index. |
| Async work | Emails go out asynchronously, as in `EmailTemplatesUtils.sendContactEmail` and the order notification. |
| Secrets | Payment and shipping module keys are encrypted by `EncryptionImpl` before being saved. |

## Where each feature lives
| Feature | API | Logic | Entity |
|---|---|---|---|
| Products | `ProductApi`, `ProductApiV2` | `ProductCommonFacadeImpl`, `ProductServiceImpl` | `Product` |
| Options and attributes | `ProductAttributeOptionApi` | `ProductOptionFacadeImpl` | `ProductOption`, `ProductAttribute` |
| Variants | `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi` |  | `ProductVariant`, `ProductVariation` |
| Stock and prices | `ProductInventoryApi`, `ProductPriceApi` | `ProductInventoryFacadeImpl` | `ProductAvailability`, `ProductPrice` |
| Categories | `CategoryApi` | `CategoryFacadeImpl`, `CategoryServiceImpl` | `Category` |
| Catalogs and groups | `CatalogApi`, `ProductGroupApi` | `CatalogFacadeImpl` | `Catalog`, `ProductRelationship` |
| Cart | `ShoppingCartApi` | `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl` | `ShoppingCart` |
| Checkout and orders | `OrderApi` | `facade.OrderFacadeImpl`, `OrderServiceImpl` | `Order` |
| Payments | `OrderPaymentApi`, `PaymentApi` | `PaymentServiceImpl` | `Transaction` |
| Shipping | `OrderShippingApi`, `ShippingConfigurationApi` | `ShippingServiceImpl` | `Quote` |
| Tax | `TaxClassApi`, `TaxRatesApi` |  | `TaxClass`, `TaxRate` |
| Customers | `CustomerApi`, `AuthenticateCustomerApi` | `facade.CustomerFacadeImpl` | `Customer` |
| Content | `ContentApi`, `ContentAdministrationApi` | `ContentFacadeImpl`, `ContentServiceImpl` | `Content` |
| Stores | `MerchantStoreApi` | `StoreFacadeImpl`, `MerchantStoreServiceImpl` | `MerchantStore` |
| Admin users and permissions | `UserApi`, `SecurityApi` | `UserFacadeImpl` | `User`, `Group`, `Permission` |

## Files to open first
Open these to get your bearings in the code:

1. **`ShopApplication.java`** (sm-shop): the application entry point.
2. **`application.properties`** (sm-shop): main configuration, actuator and upload limits.
3. **`OrderFacadeImpl.java`** (sm-shop): checkout, order totals and shipping quotes.
4. **`SalesManagerEntityServiceImpl.java`** (sm-core): generic base that most services and saves go through.
