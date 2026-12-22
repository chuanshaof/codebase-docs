# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [How a request moves through the code](#how-a-request-moves-through-the-code): the big picture: the layers a request passes through, the modules they sit in, and one real request
2. [Each layer in detail](#each-layer-in-detail): how the layers stack, what each does, and the rule to know there
3. [Shared concerns](#shared-concerns): security, errors, caching and the like, which every feature relies on
4. [Where each feature lives](#where-each-feature-lives): which classes hold each feature
5. [Files to open first](#files-to-open-first): where to start reading the code

**Summary.** The code is layered, not split by feature. A controller in `sm-shop` receives the request and calls a facade. The facade converts API objects to entities and calls services in `sm-core`. Services use Spring Data repositories, or a payment, shipping or file module. On the way back, a mapper or populator builds the `Readable...` response.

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

- **`sm-core`:** services, repositories, and the payment, shipping, mail, file and search integrations
- **`sm-shop`:** the web application: controllers, facades, mappers, security and startup

**One real request: what each layer hands the next** (Guest checkout; types from the code, every step in [flows](3-flows.md)):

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
    S1["Payment and shipping modules"]
    S2["File storage"]
  end
```

1. **Controllers** (`OrderApi`): receive HTTP calls, in `sm-shop` under `store.api.v1` and similar packages. `/private/` in a URL marks staff calls, `/auth/` marks logged-in customers (inferred).
2. **Facades** (`facade.OrderFacadeImpl`): join several services into one use case, in `sm-shop`. Check the package: two `OrderFacadeImpl`, `CustomerFacadeImpl` and `ShoppingCartFacadeImpl` classes exist.
3. **Services** (`OrderServiceImpl`): hold business rules, in `sm-core` under `business.services`. Most inherit save and delete from `SalesManagerEntityServiceImpl`, where `create` and `update` both just call `save`.
4. **Repositories**: Spring Data interfaces in `sm-core`. Paged queries live in separate `Pageable...` interfaces. Pass the store, because it scopes most results.
5. **Entities**: JPA classes in `sm-core-model`. Do not return them from an endpoint; convert them to a `Readable...` class first.

**Used along the way:**

- **Mappers and populators:** convert between entities and API objects, in `sm-shop`. A null `Language` means return all translations, as `ReadableCategoryMapper.convert` shows.
- **Payment and shipping modules:** implement `PaymentModule` or `ShippingQuoteModule` in `sm-core`. Each store's settings for them are encrypted JSON in `MERCHANT_CONFIGURATION`.
- **File storage:** classes behind `ContentAssetsManager` in `sm-core`. Several implementations exist, so find which one your environment configures before debugging.

## Shared concerns
Handled once for the whole app, not in each feature:

| Concern | How it's done |
|---|---|
| Security | Login returns a JWT built by `JWTTokenUtil`; staff calls then check group and store through `AuthorizationUtils`. |
| Transactions | Few are visible; `ShoppingCartServiceImpl` marks its methods, and generic saves flush at once in `SalesManagerEntityServiceImpl`. |
| Error handling | `RestErrorHandler` turns exceptions into a JSON error with status 400, 401, 404 or 500. |
| Caching | Country and language lookups use `@Cacheable`; `CacheUtils` handles manual entries, and `CacheApi` clears them per store. |
| Validation | Payment and shipping settings are checked by each module's `validateModuleConfiguration`; request validation is not visible in the digest. |
| Events | `PublishProductAspect` publishes product changes, and `IndexProductEventListener` reloads the product for search indexing (inferred). |
| Async work | Customer and order emails run in the background with `@Async`, so failures do not reach the caller (inferred). |
| Languages | Translated text sits in separate `...Description` rows, chosen by the request's `Language`. |

## Where each feature lives
| Feature | API | Logic | Entity |
|---|---|---|---|
| Stores | `MerchantStoreApi` | `StoreFacadeImpl` | `MerchantStore` |
| Products | `ProductApi`, `ProductApiV2` | `ProductCommonFacadeImpl`, `ProductServiceImpl` | `Product` |
| Variants | `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi` |  | `ProductVariant` |
| Options and attributes | `ProductAttributeOptionApi` | `ProductOptionFacadeImpl` | `ProductOption`, `ProductAttribute` |
| Stock and prices | `ProductInventoryApi`, `ProductPriceApi` |  | `ProductAvailability`, `ProductPrice` |
| Categories | `CategoryApi` | `CategoryFacadeImpl`, `CategoryServiceImpl` | `Category` |
| Cart | `ShoppingCartApi` | `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl` | `ShoppingCart` |
| Orders | `OrderApi` | `facade.OrderFacadeImpl`, `OrderServiceImpl` | `Order` |
| Payments | `OrderPaymentApi`, `PaymentApi` | `PaymentServiceImpl` | `Transaction` |
| Shipping | `OrderShippingApi`, `ShippingConfigurationApi` | `ShippingServiceImpl` | `Quote` |
| Taxes | `TaxClassApi`, `TaxRatesApi` | `TaxFacadeImpl` | `TaxRate` |
| Customers | `CustomerApi`, `AuthenticateCustomerApi` | `facade.CustomerFacadeImpl` | `Customer` |
| Staff users | `UserApi`, `AuthenticateUserApi` | `UserFacadeImpl` | `User` |
| Content and files | `ContentApi`, `ContentAdministrationApi` | `ContentFacadeImpl`, `ContentServiceImpl` | `Content` |
| Search | `SearchApi`, `SearchToolsApi` | `SearchServiceImpl` |  |

## Files to open first
Open these to get your bearings in the code:

1. **`ShopApplication.java`** (sm-shop): the main class that starts everything
2. **`OrderFacadeImpl.java`** (sm-shop): checkout, the most important business flow
3. **`Product.java`** (sm-core-model): the centre of the catalog data
4. **`SalesManagerEntityServiceImpl.java`** (sm-core): the save and delete code most services inherit
