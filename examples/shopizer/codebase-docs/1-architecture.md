# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [How a request moves through the code](#how-a-request-moves-through-the-code): the big picture of the layers a request passes through, and the modules they sit in
2. [Follow one request: Checkout of a cart](#follow-one-request-checkout-of-a-cart): one real request, class by class, down those layers
3. [Files to open first](#files-to-open-first): where to start reading the code
4. [Each layer in detail](#each-layer-in-detail): what each layer does, where it lives, and the rule to know there
5. [Where each feature lives](#where-each-feature-lives): which classes hold each feature
6. [Shared concerns](#shared-concerns): security, errors, caching and the like, which every feature relies on
7. [Where the code breaks its own pattern](#where-the-code-breaks-its-own-pattern): the exceptions to all of the above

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

## Follow one request: Checkout of a cart
`POST /api/v1/cart/{code}/checkout` as it moves down the boxes above, one class per box (traced from the code; the whole flow is in [flows](3-flows.md)).

1. **Take requests** (controller, sm-shop): [`OrderApi`](../sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java)
2. **Business logic** (service, sm-shop): [`facade.CustomerFacadeImpl`](../sm-shop/src/main/java/com/salesmanager/shop/store/controller/customer/facade/CustomerFacadeImpl.java)
3. **Business logic** (service, sm-core): [`CustomerServiceImpl`](../sm-core/src/main/java/com/salesmanager/core/business/services/customer/CustomerServiceImpl.java)
4. **Read and write tables** (repository, sm-core): [`CustomerRepository`](../sm-core/src/main/java/com/salesmanager/core/business/repositories/customer/CustomerRepository.java)
5. **Database**: writes `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, `ORDERS`, `ORDER_ATTRIBUTE`, `ORDER_PRODUCT`, `ORDER_PRODUCT_ATTRIBUTE` +8

## Files to open first
Open these to get your bearings before reading further:
1. [**`ShopApplication.java`**](../sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java) (sm-shop): the entry point that starts Spring Boot.
2. [**`OrderFacadeImpl.java`**](../sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java) (sm-shop): checkout, shipping quotes and order handling.
3. [**`SalesManagerEntityServiceImpl.java`**](../sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java) (sm-core): base service every entity service extends.
4. [**`RestErrorHandler.java`**](../sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java) (sm-shop): how exceptions become HTTP error responses.

## Each layer in detail
- **Controllers:** `*Api` classes under `com.salesmanager.shop.store.api` in `sm-shop`; resolve store and language, then delegate to one facade. Keep business logic out of them.
- **Facades:** `*FacadeImpl` in `sm-shop`; turn API objects into entities and back. Two `CustomerFacade`, `OrderFacade` and `ShoppingCartFacade` versions exist; check the package.
- **Converters:** mappers (`Mapper.convert`, `Mapper.merge`) and older populators (`populate`); new code tends to use mappers (inferred).
- **Services:** `*ServiceImpl` in `sm-core`, most extending `SalesManagerEntityServiceImpl`; its `save` calls `saveAndFlush`, so every save hits the database immediately.
- **Repositories:** Spring Data interfaces in `sm-core`, plus `*RepositoryImpl` and `Pageable*Repository` classes for custom and paged queries.
- **Integration modules:** payment, shipping and file storage implementations in `sm-core`; the active one is chosen from encrypted merchant configuration.
- **Entities:** JPA classes in `sm-core-model` extending `SalesManagerEntity`; many have a separate `*Description` entity per language.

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

## Shared concerns
Handled once for the whole app, not in each feature:
- **Security:** JWT tokens from `JWTTokenUtil`, checked by `JWTAdminAuthenticationProvider` and `JWTCustomerAuthenticationProvider`; staff checks use `AuthorizationUtils.authorizeUser` and `UserFacadeImpl.authorizedGroup`.
- **Store scoping:** `AuthorizationUtils.authorizeUser` lets superadmins through and checks `UserFacadeImpl.authorizedStore` for everyone else.
- **Error handling:** `RestErrorHandler` maps `ServiceRuntimeException`, `ResourceNotFoundException`, `UnauthorizedException` and others to JSON `ErrorEntity` with HTTP status.
- **Transactions:** `@Transactional` appears on `ShoppingCartServiceImpl` methods; most other services rely on `saveAndFlush` per call (inferred from the digest).
- **Caching:** `CacheUtils` wraps a Spring `Cache`; `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode` are `@Cacheable`; `CacheApi.clearCache` evicts a store.
- **Events:** `ProductImageServiceImpl` and `PublishProductAspect` publish product events; `IndexProductEventListener` refreshes the search index.
- **Async:** emails run `@Async`, for example `EmailTemplatesUtils.sendContactEmail` and `facade.OrderFacadeImpl.notify`.
- **Secrets:** module settings are encrypted with `EncryptionImpl.encrypt` before `MerchantConfigurationServiceImpl.saveOrUpdate` stores them.

## Where the code breaks its own pattern
- `ShoppingCartServiceImpl.getByCode` calls `SalesManagerEntityServiceImpl.delete`, so reading a cart can delete data.
- `OrderShippingApi.shipping` is a GET that writes `SHIPPING_QUOTE` and `MERCHANT_LOG`.
- `ProductImageApi`, `ProductApi.addProductToCategory` and `ProductManufacturerApi.delete` call services directly from the controller, skipping a facade.
- `MerchantStoreApi.validateUserPermission` does its own store check; its comment says Spring Security should be used.
- `CategoryApi` checks groups with `UserFacadeImpl.authorizedGroup`, while `ProductApi.create` shows no such call in its flow.
- `ContentApi.addFolder` is mapped as DELETE and has an empty body.
- `FilesController` and `ImagesController` serve bytes outside the `/api` tree and return placeholders instead of errors.
- `SystemRESTController` and `StoreContactRESTController` use an older `/services` URL style.
