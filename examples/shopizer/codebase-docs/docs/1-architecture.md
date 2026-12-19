# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**Summary.** A layered Spring app: REST controllers, facades, services, Spring Data repositories, JPA entities. Payment, shipping and storage are pluggable modules behind interfaces. Several parts exist twice, in old and new versions.

## Modules
- `sm-core-model`: JPA entities such as `Product`, `Order`, `Customer`, `MerchantStore`, plus `ServiceException`.
- `sm-core`: services, repositories and integration modules (payment, shipping, CMS storage), caching and event listeners.
- `sm-core-modules`: not shown in the digest beyond a constants class. (inferred) extra integration code.
- `sm-shop-model`: request and response objects, such as `Persistable*` and `Readable*` classes.
- `sm-shop`: controllers, facades, mappers, populators, security, e-mail utilities and `ShopApplication`.

## Request path
1. A `*Api` controller in `sm-shop` receives the call. Most resolve the store and language from request parameters.
2. It calls a facade, for example `CategoryFacadeImpl` or `ProductCommonFacadeImpl`. Facades hold the business steps.
3. The facade calls services in `sm-core`, such as `CategoryServiceImpl`. Most extend `SalesManagerEntityServiceImpl`.
4. Services call repositories. Raw SQL appears in custom repositories such as `ProductRepositoryImpl` and `OrderRepositoryImpl`.
5. Results come back as entities. Mappers (`ReadableCategoryMapper`) and older populators (`ReadableProductPopulator`) convert them to response objects.

## Cross-cutting parts
- **Security.** JWT tokens come from `JWTTokenUtil`. Customers and admin users have separate login controllers and authentication providers. `PasswordEncoder` hashes passwords.
- **Authorisation.** Admin controllers call `AuthorizationUtils.authorizeUser` or `UserFacadeImpl.authorizedGroup`. `FilesController.downloadProduct` uses `@PreAuthorize("hasRole('PRODUCTS')")`.
- **Transactions.** `@Transactional` appears on `ShoppingCartServiceImpl` methods. `SalesManagerEntityServiceImpl.save` calls `saveAndFlush`. The digest shows no transaction on the checkout path.
- **Errors.** `RestErrorHandler` maps exceptions to JSON `ErrorEntity` with 400, 401, 404 or 500.
- **Caching.** `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`. `CacheUtils` wraps a Spring `Cache`. `CacheApi` clears it per store.
- **Validation.** Not visible in the digest, apart from `FileNameUtils.validFileName` and `Validate.notNull` calls in populators.
- **Events and async.** `ProductImageServiceImpl` and `PublishProductAspect` publish events. `IndexProductEventListener` reacts. `@Async` sends e-mail from `EmailTemplatesUtils` and `OrderFacadeImpl.notify`.

## Where the code breaks its own pattern
- **Facades twice.** `facade.OrderFacadeImpl` and `order.OrderFacadeImpl` coexist. So do `facade.CustomerFacadeImpl` and `customer.CustomerFacadeImpl`. The second set carries the newer model (v1).
- **API versions.** `ProductApi` (v1) and `ProductApiV2` both write products. `ProductCommonFacadeImpl` says v2 should use variants.
- **Layer skipping.** Controllers call `SalesManagerEntityService.getById` and `.delete` directly (`ProductApi.delete`, `ProductImageApi.deleteImage`, `ProductManufacturerApi.delete`). `OrderApi.checkout` calls `CustomerServiceImpl.getByNick` itself.
- **Two conversion styles.** Mappers and populators do the same job.
- **Legacy controllers.** `FilesController` and `ImagesController` serve `/static/**` (not found in code) outside `/api`.
- **Stubs.** `ContentApi.addFolder` is a `DELETE` with an empty body. Payment authorize, capture and refund show no project calls.
- **Generic service.** `SalesManagerEntityServiceImpl.create` and `.update` only call `save`, though the interface comment says `create` may fire listeners.

## Limits of this view
Call resolution is 99%, but dependency-injection wiring, reflection and security configuration are not visible. 116 flows and 1157 types were cut for size.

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
