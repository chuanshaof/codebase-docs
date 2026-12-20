# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [How a request moves through the code](#how-a-request-moves-through-the-code): the big picture: the layers a request passes through, the modules they sit in, and one real request
2. [Each layer in detail](#each-layer-in-detail): what each layer does, where it lives, and the rule to know there
3. [Shared concerns](#shared-concerns): security, errors, caching and the like, which every feature relies on
4. [Where each feature lives](#where-each-feature-lives): which classes hold each feature
5. [Files to open first](#files-to-open-first): where to start reading the code

**Summary.** A request reaches a REST controller in `sm-shop`, which resolves the store and language, then calls a facade. The facade converts API objects with mappers or populators and calls core services in `sm-core`. Services use Spring Data repositories over the entities in `sm-core-model`. External systems sit behind module interfaces such as `PaymentModule`, `ShippingQuoteModule` and `FileGet`.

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

- **`sm-core`:** services, repositories, payment and shipping modules, file storage managers, email and search integration.
- **`sm-shop`:** the Spring Boot application, REST controllers, facades, mappers, populators and security.

**One real request: what each layer hands the next** (Checkout of a cart; types from the code, every step in [flows](3-flows.md)):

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
- **Controllers:** `*Api` classes under `com.salesmanager.shop.store.api` in `sm-shop`; resolve store and language, then delegate to one facade. Keep business logic out of them.
- **Facades:** `*FacadeImpl` in `sm-shop`; turn API objects into entities and back. Two `CustomerFacade`, `OrderFacade` and `ShoppingCartFacade` versions exist; check the package.
- **Converters:** mappers (`Mapper.convert`, `Mapper.merge`) and older populators (`populate`); new code tends to use mappers (inferred).
- **Services:** `*ServiceImpl` in `sm-core`, most extending `SalesManagerEntityServiceImpl`; its `save` calls `saveAndFlush`, so every save hits the database immediately.
- **Repositories:** Spring Data interfaces in `sm-core`, plus `*RepositoryImpl` and `Pageable*Repository` classes for custom and paged queries.
- **Integration modules:** payment, shipping and file storage implementations in `sm-core`; the active one is chosen from encrypted merchant configuration.
- **Entities:** JPA classes in `sm-core-model` extending `SalesManagerEntity`; many have a separate `*Description` entity per language.

## Shared concerns
Handled once for the whole app, not in each feature:

| Concern | How it's done |
|---|---|
| Security | JWT tokens from `JWTTokenUtil`, checked by `JWTAdminAuthenticationProvider` and `JWTCustomerAuthenticationProvider`; staff checks use `AuthorizationUtils.authorizeUser` and `UserFacadeImpl.authorizedGroup`. |
| Store scoping | `AuthorizationUtils.authorizeUser` lets superadmins through and checks `UserFacadeImpl.authorizedStore` for everyone else. |
| Error handling | `RestErrorHandler` maps `ServiceRuntimeException`, `ResourceNotFoundException`, `UnauthorizedException` and others to JSON `ErrorEntity` with HTTP status. |
| Transactions | `@Transactional` appears on `ShoppingCartServiceImpl` methods; most other services rely on `saveAndFlush` per call (inferred from the digest). |
| Caching | `CacheUtils` wraps a Spring `Cache`; `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode` are `@Cacheable`; `CacheApi.clearCache` evicts a store. |
| Events | `ProductImageServiceImpl` and `PublishProductAspect` publish product events; `IndexProductEventListener` refreshes the search index. |
| Async | Emails run `@Async`, for example `EmailTemplatesUtils.sendContactEmail` and `facade.OrderFacadeImpl.notify`. |
| Secrets | Module settings are encrypted with `EncryptionImpl.encrypt` before `MerchantConfigurationServiceImpl.saveOrUpdate` stores them. |

## Where each feature lives
| Feature | API | Logic | Entity |
|---|---|---|---|
| Catalog and products | `ProductApi`, `ProductApiV2` | `ProductCommonFacadeImpl`, `ProductServiceImpl` | `Product` |
| Options and attributes | `ProductAttributeOptionApi` | `ProductOptionFacadeImpl`, `ProductOptionServiceImpl` | `ProductAttribute` |
| Variants | `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi` |  | `ProductVariant`, `ProductVariation` |
| Stock and prices | `ProductInventoryApi`, `ProductPriceApi` | `ProductInventoryFacadeImpl` | `ProductAvailability`, `ProductPrice` |
| Categories | `CategoryApi` | `CategoryFacadeImpl`, `CategoryServiceImpl` | `Category` |
| Cart | `ShoppingCartApi` | `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl` | `ShoppingCart` |
| Checkout and orders | `OrderApi` | `facade.OrderFacadeImpl`, `OrderServiceImpl` | `Order` |
| Payments | `OrderPaymentApi`, `PaymentApi` | `PaymentServiceImpl` | `Transaction` |
| Shipping | `OrderShippingApi`, `ShippingConfigurationApi` | `ShippingServiceImpl` | `Quote` |
| Customers | `CustomerApi`, `AuthenticateCustomerApi` | `facade.CustomerFacadeImpl`, `CustomerServiceImpl` | `Customer` |
| Staff users and security | `UserApi`, `AuthenticateUserApi`, `SecurityApi` | `UserFacadeImpl` | `User` |
| Stores | `MerchantStoreApi` | `StoreFacadeImpl`, `MerchantStoreServiceImpl` | `MerchantStore` |
| Content | `ContentApi`, `ContentAdministrationApi` | `ContentFacadeImpl`, `ContentServiceImpl` | `Content` |
| Tax | `TaxClassApi`, `TaxRatesApi` |  | `TaxClass`, `TaxRate` |
| Search | `SearchApi`, `SearchToolsApi` | `SearchServiceImpl` |  |

## Files to open first
Open these to get your bearings in the code:

1. **`ShopApplication.java`** (sm-shop): the entry point that starts Spring Boot.
2. **`OrderFacadeImpl.java`** (sm-shop): checkout, shipping quotes and order handling.
3. **`SalesManagerEntityServiceImpl.java`** (sm-core): base service every entity service extends.
4. **`RestErrorHandler.java`** (sm-shop): how exceptions become HTTP error responses.
