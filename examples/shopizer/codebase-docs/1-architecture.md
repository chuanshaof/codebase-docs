# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

The system is a layered Spring Boot monolith in five Maven modules. A request goes controller, facade, service, repository. Populators and mappers convert between JPA entities and API objects. Security, error handling and caching sit across the layers, but the code applies them unevenly.

## Modules and roles
- `sm-core-model` holds JPA entities. All extend `SalesManagerEntity`, which defines the id, `isNew` and comparison.
- `sm-core` holds the business layer. Services extend `SalesManagerEntityServiceImpl`, a generic CRUD base over a `JpaRepository`.
- `sm-core` also holds the integration modules: CMS storage, payment (`PaymentModule`), shipping (`ShippingQuoteModule`), email and search.
- `sm-shop-model` holds API objects. `Persistable*` types come in, `Readable*` types go out.
- `sm-shop` holds controllers, facades, mappers, populators, security and the boot class.

## Request path
1. A controller in `sm-shop` (for example `ShoppingCartApi`) receives the call. The store and language arrive as injected `MerchantStore` and `Language` arguments.
2. The controller calls a facade, such as `facade.ShoppingCartFacadeImpl` or `CategoryFacadeImpl`.
3. The facade converts input with a mapper (`PersistableCatalogMapper`) or populator (`CustomerPopulator`). It then calls a service.
4. The service (`ShoppingCartServiceImpl`) calls a Spring Data repository (`ShoppingCartRepository.findByCode`).
5. The facade converts the result with a `Readable*` mapper or populator and returns it.

Every service inherits `save`, `create`, `update` and `delete` from `SalesManagerEntityServiceImpl`. `create` and `update` both call `save`, which calls `saveAndFlush`. The interface Javadoc says to prefer `create` because of creation listeners. The base class has no such listeners, so the three methods do the same thing.

## Multi-store model
- `MerchantStore` has a `parent` and child `stores`, plus a `retailer` flag. `StoreFacadeImpl.getChildStores` and `MarketPlaceApi` work on this tree.
- Almost every service method takes a `MerchantStore`. Tenant isolation depends on that argument and on the checks below.

## Security
- Login goes through Spring `AuthenticationManager`. `JWTTokenUtil.generateToken` then issues a token (`AuthenticateUserApi`, `AuthenticateCustomerApi`).
- Separate managers exist for admins and customers: `JWTAdminAuthenticationManager` and `JWTCustomerAuthenticationManager`.
- Passwords use Spring `PasswordEncoder` (`facade.CustomerFacadeImpl.changePassword`, `UserFacadeImpl`).
- Admin permission checks are mostly hand-written in controllers. `UserFacadeImpl.authorizedGroup` checks groups. `AuthorizationUtils.authorizeUser` adds a store check unless the user is superadmin.
- Only `FilesController.downloadProduct` shows a declarative `@PreAuthorize("hasRole('PRODUCTS')")`.
- Breaks the pattern: `MerchantStoreApi.validateUserPermission` carries a "TODO reviewed Spring Security should be used". Many private flows, such as `CatalogApi` and `ProductApi.create`, show no authorization call in their call trees.
- The URL convention is `/private/` for admin and `/auth/` for customers. The security config itself is not in the digest (analysis gap).

## Transactions
- `@Transactional` is visible only on `ShoppingCartServiceImpl` methods (`getByCode`, `getById`, `getPopulatedShoppingCart`, `deleteShoppingCartItem`).
- `OrderServiceImpl.processOrder` and `facade.OrderFacadeImpl.processOrder` show no annotation within the depth limit. Whether checkout is atomic is not visible.
- Read endpoints write data. `ShoppingCartApi.getByCode` writes `SHOPPING_CART` tables (inferred: the cart is refreshed on load). `OrderShippingApi.shipping` (GET) writes `SHIPPING_QUOTE` and `MERCHANT_LOG`.

## Error handling
- `RestErrorHandler` maps exceptions to statuses. `RestApiException`, `ServiceRuntimeException` and `ConversionRuntimeException` give 400. `ResourceNotFoundException` gives 404. `UnauthorizedException` gives 401. Any other `Exception` gives 500.
- The generic handler calls `Objects.requireNonNull(exception.getCause())`. An exception without a cause throws inside the handler.
- The `ServiceRuntimeException` handler walks `getCause()` without a null check, with the same effect.
- Error bodies include the root cause message, so internal messages reach clients.
- `ShopErrorController.handleCatchAllException` serves `/error`. `FileUploadExceptionAdvice` handles upload errors (inferred from the name).

## Caching
- `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode` are `@Cacheable`.
- `CacheUtils` wraps a Spring `Cache` (put, get, evict). `CacheApi.clearCache` evicts a store's keys.
- Hibernate second-level cache uses Ehcache (`hibernate-ehcache`). Infinispan backs one CMS storage option.

## Validation
- Input checks live in facades and utilities, for example `FileNameUtils.validFileName` in `ContentAdministrationApi.upload` and `CredentialsServiceImpl.validateCredentials` at checkout.
- `validation-api` and `antisamy` are dependencies. Where they apply is not visible in the digest.

## Events and async
- `ProductImageServiceImpl` and `PublishProductAspect` publish product events. `IndexProductEventListener` reloads the product and updates the search index (inferred from the name).
- `@Async` methods send mail and notifications: `facade.OrderFacadeImpl.notify`, `EmailTemplatesUtils.sendContactEmail`, `facade.CustomerFacadeImpl.notifyNewCustomer`, `customer.CustomerFacadeImpl.resetPasswordRequest`.
- `ShopApplicationConfiguration.applicationReadyCode` only logs the working directory.
- `UserContext` keeps per-request state in a `ThreadLocal`.

## Integration configuration
- Payment and shipping module settings are stored as encrypted JSON in `MERCHANT_CONFIGURATION`.
- `PaymentServiceImpl.savePaymentModuleConfiguration` validates the module, decrypts, merges, re-encrypts with `EncryptionImpl` and saves.
- `ConfigurationModulesLoader.loadIntegrationConfigurations` parses that JSON.

## Where the code breaks its own pattern
- Two facade generations coexist: `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`, `facade.CustomerFacadeImpl` and `customer.CustomerFacadeImpl`. Checkout calls both.
- Populators and MapStruct-style mappers coexist. `ReadableProductPopulator` carries "TODO use ProductImageMapper".
- Product v1 (`ProductApi`, `ProductCommonFacadeImpl`) and v2 (`ProductApiV2`) both write the product tables. The v1 facade's Javadoc recommends v2 variants.
- Some controllers skip the facade. `ProductImageApi.uploadImage` and `OrderApi.updateOrderStatus` call services directly.
- Some handlers are empty: `ContentApi.addFolder` is a `DELETE` mapping with an empty body that returns 201.
- Legacy controllers under `/services/` (`SystemRESTController`, `StoreContactRESTController`) sit beside `/api/`.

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
