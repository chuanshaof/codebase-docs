# Architecture reference (every detail)
Read in order: [0-overview](../0-overview.md) > [1-architecture](../1-architecture.md) > [2-data-model](../2-data-model.md) > [3-flows](../3-flows.md) > [4-risks](../4-risks.md) | Look up: [5-api](../5-api.md) · [6-integrations](../6-integrations.md) | Readable summary of this page: one folder up.

**On this page:**
1. [Each layer in detail](#each-layer-in-detail): what each layer does, where it lives, and the rule to know there
2. [Where each feature lives](#where-each-feature-lives): which classes hold each feature
3. [Shared concerns](#shared-concerns): security, errors, caching and the like, which every feature relies on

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

