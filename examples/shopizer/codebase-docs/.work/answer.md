=== README.md ===
**Summary.** Shopizer is a multi-store e-commerce backend in Java 11 and Spring Boot 2.5.12. It serves catalog, cart, checkout, orders, customers and content. Shops and admin front ends call its JSON REST API under `/api/v1` and `/api/v2`. Public calls are anonymous. Customer and admin calls use JWT tokens.

## What it needs to run
- Entry point: `ShopApplication.main` in sm-shop. It calls `SpringApplication.run`.
- Config: `sm-shop/src/main/resources/application.properties`. Tests use `sm-shop/src/test/resources/application-test.properties` and `sm-core/src/test/resources/application.properties`.
- Database: a relational database through Spring Data JPA. The dependencies include `mysql-connector-java` and `h2`.
- File storage: one of S3 (`S3StaticContentAssetsManagerImpl`), Google Cloud Storage (`GCPStaticContentAssetsManagerImpl`), Infinispan or local files. The analysis cannot show which one is wired.
- Mail: `DefaultEmailSenderImpl` (`JavaMailSender`) or `SESEmailSenderImpl` (Amazon SES), with Freemarker templates.
- Payment providers: `PaymentModule` has 7 implementations, among them `BraintreePayment`, `Stripe3Payment`, `PayPalRestPayment` and `BeanStreamPayment`.
- Shipping providers: `UPSShippingQuote`, `USPSShippingQuote`, the Canada Post starter and rule-based modules.
- Search: an OpenSearch starter behind `SearchModule`, used by `SearchServiceImpl`.
- GeoIP: a MaxMind `DatabaseReader` in `GeoLocationImpl`.

## Module map
- `sm-core-model`: JPA entities (`Product`, `Order`, `Customer`, `MerchantStore`) and shared model types.
- `sm-core`: services, repositories, CMS storage, payment and shipping modules, email, caching.
- `sm-core-modules`: module contracts and constants shared by integration modules.
- `sm-shop-model`: API request and response objects (`Persistable*`, `Readable*`).
- `sm-shop`: the Spring Boot application, REST controllers, facades, mappers, populators and security.

## Start here
1. `ShopApplication`: the boot class. Shows where the application starts.
2. `RestErrorHandler`: how every exception becomes an HTTP status and error body.
3. `ShoppingCartApi` and `facade.ShoppingCartFacadeImpl`: the cart, the most used public flow.
4. `OrderApi` and `facade.OrderFacadeImpl.processOrder`: checkout, the largest write path.
5. `SalesManagerEntityServiceImpl`: the generic base of all services; save, delete and lookup by id.
6. `PaymentServiceImpl`: how payment modules are configured and called.
7. `UserFacadeImpl` and `AuthorizationUtils`: how admin permission and store access are checked.
8. `ProductCommonFacadeImpl` and `ProductApiV2`: the two generations of product management.

## Capabilities
- Catalog: `ProductApi`, `ProductApiV2`, `CategoryApi`, `CatalogApi`; `ProductServiceImpl`, `CategoryServiceImpl`; `Product`, `Category`.
- Variants and options: `ProductVariantApi`, `ProductVariationApi`, `ProductAttributeOptionApi`; `ProductVariant`, `ProductOption`.
- Inventory and prices: `ProductInventoryApi`, `ProductPriceApi`; `ProductAvailability`, `ProductPrice`.
- Cart: `ShoppingCartApi`; `ShoppingCartServiceImpl`; `ShoppingCart`, `ShoppingCartItem`.
- Checkout and orders: `OrderApi`, `OrderTotalApi`, `OrderShippingApi`; `OrderServiceImpl`; `Order`.
- Payments: `OrderPaymentApi`, `PaymentApi`; `PaymentServiceImpl`; `Transaction`.
- Shipping: `ShippingConfigurationApi`, `ShippingExpeditionApi`; `ShippingServiceImpl`; `ShippingOrigin`.
- Customers: `CustomerApi`, `AuthenticateCustomerApi`, `ResetCustomerPasswordApi`; `facade.CustomerFacadeImpl`; `Customer`.
- Admin users and security: `UserApi`, `AuthenticateUserApi`, `SecurityApi`; `UserFacadeImpl`; `User`, `Group`, `Permission`.
- Stores: `MerchantStoreApi`, `MarketPlaceApi`; `StoreFacadeImpl`; `MerchantStore`.
- Content: `ContentApi`, `ContentAdministrationApi`; `ContentServiceImpl`; `Content`.
- Tax: `TaxClassApi`, `TaxRatesApi`; `TaxClass`, `TaxRate`.
- Search: `SearchApi`, `SearchToolsApi`; `SearchServiceImpl`.

## Tech stack
- Spring Boot 2.5 (web MVC, Data JPA, Security, AOP, Actuator), Hibernate with Ehcache, Infinispan.
- JWT via `jjwt`, MapStruct, Drools (KIE), Freemarker, Springfox Swagger, Jackson, AWS SDK, Google Cloud Storage.

=== architecture.md ===
# Architecture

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

=== flows.md ===
# Main flows

These are the flows that move money, orders and customer data. Write paths come first. Steps come from the call trees. Many deeper calls hit the analysis depth limit.

## Checkout as a logged-in customer
Trigger: `POST /api/v1/auth/cart/{code}/checkout` → `OrderApi.checkout`.
1. `CustomerServiceImpl.getByNick` loads the customer from the token's user name.
2. `ShoppingCartServiceImpl.getByCode` loads the cart (`@Transactional`).
3. `facade.OrderFacadeImpl.processOrder` builds the order. It runs `PersistableOrderApiPopulator.populate`, `OrderProductPopulator.populate` and `ShippingQuoteServiceImpl.getShippingSummary`.
4. `OrderServiceImpl.caculateOrderTotal` computes totals. `PersistablePaymentPopulator.populate` builds the payment.
5. `OrderServiceImpl.processOrder` persists the order and transaction (inferred: it calls the payment module).
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart. `facade.OrderFacadeImpl.notify` sends mail (`@Async`).
7. `order.OrderFacadeImpl.orderConfirmation` builds the response.

Writes: `ORDERS`, `ORDER_PRODUCT*`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART*`, `CUSTOMER`. Reads: tax, product, shipping quote, currency and zone tables.
Outside calls: the payment provider (inferred), mail.
Failure: exceptions reach `RestErrorHandler`. No transaction boundary is visible over steps 3-6, so a partial write is possible (gap: depth limit).

## Guest checkout
Trigger: `POST /api/v1/cart/{code}/checkout` → `OrderApi.checkout`.
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the supplied credentials.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds the customer and calls `CustomerServiceImpl.saveOrUpdate`.
4. The code sets `Customer.setAnonymous(false)`, then calls `facade.CustomerFacadeImpl.checkIfUserExists`.
5. `facade.OrderFacadeImpl.processOrder` runs as above. Inside it, `Customer.setAnonymous(true)` and `setNick(null)` appear.
6. `order.OrderFacadeImpl.orderConfirmation` builds the response.

Writes and reads: as the logged-in checkout. A `CUSTOMER` row is written before the order (inferred: every guest becomes a customer record).
Failure: if the order fails after step 3, the customer row may remain (inferred).

## Payment initialisation
Trigger: `POST /api/v1/cart/{code}/payment/init` (and `/auth/` variant) → `OrderPaymentApi.init`.
1. `ShoppingCartServiceImpl.getByCode` loads the cart. The `/auth/` variant first loads the customer.
2. `PersistablePaymentPopulator.populate` builds a `Payment`.
3. `PaymentServiceImpl.initTransaction` finds configured modules (`getPaymentModulesConfigured`) and the method (`getPaymentMethodByCode`).
4. `PaymentModule.initTransaction` calls the chosen provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the `Transaction`.
6. `ReadableTransactionPopulator.populate` formats the reply.

Writes: `SM_TRANSACTION`, `SHOPPING_CART*`. Reads: `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Outside calls: the payment provider.
Failure: if the provider call succeeds and the save fails, the provider holds a transaction the database lacks (inferred).

## Add to and change the cart
Trigger: `POST /api/v1/cart` → `ShoppingCartApi.addToCart`; `PUT /api/v1/cart/{code}` → `ShoppingCartApi.modifyCart`.
1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `uniqueShoppingCartCode`.
2. For changes, `facade.ShoppingCartFacadeImpl.getCartModel` loads the cart, then the private `modifyCart` applies the item.
3. A promo code goes through `POST /api/v1/cart/{code}/promo/{promo}`, which calls `SalesManagerEntityServiceImpl.save`.
4. `ReadableShoppingCartMapper.convert` builds the reply.
5. Item removal uses `ShoppingCartServiceImpl.deleteShoppingCartItem`, then `saveOrUpdate`.

Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`. Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Outside calls: none.
Failure: errors map to 400 or 404 through `RestErrorHandler`. Even `GET /api/v1/cart/{code}` writes the cart tables.

## Shipping quote
Trigger: `POST /api/v1/cart/{code}/shipping` → `OrderShippingApi.shipping`.
1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` (cached) resolves the delivery country.
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` build the reply. `LabelUtils.getMessage` adds labels.

Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART*`. Reads: `COUNTRY`, `SHIPING_ORIGIN`, `MODULE_CONFIGURATION`, `MERCHANT_CONFIGURATION`.
Outside calls: UPS, USPS or Canada Post when configured (inferred).
Failure: the `MERCHANT_LOG` write suggests module errors are logged per store (inferred).

## Customer registration and login
Trigger: `POST /api/v1/customer/register` → `AuthenticateCustomerApi.register`; `POST /api/v1/customer/login` → `AuthenticateCustomerApi.authenticate`.
1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects a duplicate user name in the store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the model (`getCustomerModel`) and saves it (`CustomerServiceImpl.saveOrUpdate`).
3. `AuthenticationManager.authenticate` checks the credentials.
4. `UserDetailsService.loadUserByUsername` loads the principal.
5. `JWTTokenUtil.generateToken` issues the token.
6. Refresh uses `JWTTokenUtil.canTokenBeRefreshed`, which checks expiry and the last password reset.

Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`. Reads: `SM_GROUP`, `LANGUAGE`, `COUNTRY`, `ZONE`, `CUSTOMER_OPTION`.
Outside calls: none in the tree.
Failure: a bad login throws from `AuthenticationManager`. The status depends on the security config (gap).

## Product create and update (admin, v1)
Trigger: `POST /api/v1/private/product` → `ProductApi.create`; `PUT /api/v1/private/product/{id}` → `ProductApi.update`.
1. `ProductCommonFacadeImpl.saveProduct` loads the existing product with `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` copies the request into the entity.
3. `ProductServiceImpl.saveProduct` persists it.
4. Product events go to `IndexProductEventListener` (inferred: through `PublishProductAspect`).

Writes: `PRODUCT` and its description, availability, price, image, attribute, relationship and variant tables. Reads: `CATEGORY`, `MANUFACTURER`, `PRODUCT_TYPE`, `LANGUAGE`.
Outside calls: the search index (inferred).
Failure: no authorization call appears in this tree. If indexing fails, `productOfEvent` throws `RuntimeException`.

## Order status change (admin)
Trigger: `PUT /api/v1/private/orders/{id}/status` → `OrderApi.updateOrderStatus`.
1. `AuthorizationUtils.authenticatedUser` requires a logged-in admin.
2. `AuthorizationUtils.authorizeUser` checks group, superadmin role and store access.
3. `OrderServiceImpl.getOrder` loads the order.
4. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` with `setCustomerNotified(0)`.
5. `OrderServiceImpl.addOrderStatusHistory` saves it.

Writes: `ORDERS` and order child tables, `ORDER_STATUS_HISTORY`. Reads: `MERCHANT_STORE`, `USERS`.
Outside calls: none visible.
Failure: a `ServiceException` is caught and printed with `printStackTrace`. The caller may get success without a saved change.

## Payment module configuration (admin)
Trigger: `POST /api/v1/private/modules/payment` → `PaymentApi.configure`.
1. `PaymentServiceImpl.getPaymentMethods` lists modules from `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads current settings.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` calls `PaymentModule.validateModuleConfiguration`.
4. It reads `MerchantConfigurationServiceImpl.getMerchantConfiguration`, then `EncryptionImpl.decrypt`.
5. `ConfigurationModulesLoader.loadIntegrationConfigurations` parses and merges. `toJSONString` and `EncryptionImpl.encrypt` serialise.
6. `MerchantConfigurationServiceImpl.saveOrUpdate` stores the result.

Writes: `MERCHANT_CONFIGURATION`. Reads: `MODULE_CONFIGURATION`.
Outside calls: none.
Failure: validation errors propagate. A parse error becomes `ServiceException`. Shipping uses the same pattern in `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.

=== risks.md ===
# Risks

The largest risks sit in checkout consistency, authorization and error handling. Several admin payment actions look unimplemented. The analysis cut 119 flows and 58 data-access entries, so more may hide there.

1. **Checkout may not be atomic.** `facade.OrderFacadeImpl.processOrder` and `OrderServiceImpl.processOrder` write about 14 tables and call a payment module. No `@Transactional` is visible above `ShoppingCartServiceImpl`. A failure can leave a charged payment without an order, or the reverse (gap: depth limit).
2. **Error handler crashes on its own input.** `RestErrorHandler.handleServiceException(Exception)` calls `Objects.requireNonNull(exception.getCause())`. The `ServiceRuntimeException` handler dereferences `getCause()` unchecked. Exceptions without a cause escape as raw errors and hide the real failure.
3. **Error bodies leak internals.** The same handlers return the root cause message to clients. SQL or provider messages may reach the browser.
4. **Payment admin actions look empty.** `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` show no project calls. `PaymentServiceImpl.processCapturePayment` and `processRefund` exist but are not reached. An admin may believe a refund ran.
5. **Authorization is hand-written and uneven.** `AuthorizationUtils.authorizeUser` guards orders, and `UserFacadeImpl.authorizedGroup` guards categories. `CatalogApi`, `ContentApi` and `ProductApi.create` trees show no check. Cross-store writes may depend only on the URL filter (gap: security config not visible).
6. **A write outside the private path.** `ProductGroupApi.deleteGroup` serves `DELETE /api/v1/products/group/{code}` and writes `PRODUCT_RELATIONSHIP`. It lacks the `/private/` prefix that other admin writes use.
7. **Lost order status updates.** `facade.OrderFacadeImpl.updateOrderStatus` catches `ServiceException` and calls `printStackTrace`. The API can report success when nothing was saved.
8. **Cascading deletes.** `CategoryApi.delete` writes `PRODUCT`, `PRODUCT_PRICE`, `PRODUCT_REVIEW` and more. Deleting a category may delete its products. `ProductApi.delete` also removes reviews and prices.
9. **Reads that write.** `ShoppingCartApi.getByCode`, `OrderTotalApi.calculateTotal` and the `GET` `OrderShippingApi.shipping` write cart, quote and log tables. Retries, crawlers or caches cause writes and lock contention.
10. **Conflicting and dead routes.** `PATCH /api/v1/private/product/{id}` maps to both `ProductApi.changeProductOrder` and `ProductApi.update`. `ContentApi.addFolder` is an empty `DELETE` returning 201. `PUT /api/v1/private/content/{id}` (`ContentApi.updatePage`) calls nothing.

Further points:
- `ConfigurationModulesLoader.loadIntegrationConfigurations` reads `integrationOptions` only when `integrationKeys` is set. Options without keys are silently dropped.
- `ImagesController.printImage` passes a null type for an unknown `imageType`. `FilesController.downloadFile` serves files without authentication.
- `IndexProductEventListener.productOfEvent` prints to stdout and rethrows. The search index can drift from the database.
- Two facade generations and v1 and v2 product APIs duplicate logic. A fix in one may miss the other.
- `PayPalRestPayment.getAccessToken` and `PayPalExpressCheckoutPayment.initPaypalTransaction` have no static callers. Check whether PayPal works before relying on it.

## Questions for the previous team
1. Are capture, refund and authorize in `OrderPaymentApi` implemented elsewhere, or still to do?
2. Is checkout meant to run in one transaction? What happens when payment succeeds and saving fails?
3. Which storage, mail, payment and shipping implementations run in production?
4. Where does `EncryptionImpl` get its key, and how is it rotated?
5. Which security rules guard `/private/`, `/auth/` and `/services/`? Is `DELETE /api/v1/products/group/{code}` meant to be public?
6. Do clients still use the v1 product API, or can it move to v2?
7. How is the search index rebuilt after drift? Is `SearchToolsApi` the only way?
8. Are `/services/` controllers and the `/admin/home.html` redirect still in use?

=== controllers ===
- AbstractController: shared base for legacy web controllers (inferred from the name).
- AuthenticateCustomerApi: customer register, login, token refresh and password change.
- AuthenticateUserApi: admin user login and JWT token refresh.
- CacheApi: clear cached entries for one store.
- CatalogApi: admin CRUD for catalogs and their category entries.
- CategoryApi: public category browsing and admin create, update, move, delete.
- ConfigurationsApi: admin payment and shipping configuration listing; handlers call nothing.
- ContactApi: send the store contact form by email.
- ContentAdministrationApi: admin file manager for content images: list, upload, rename, remove.
- ContentApi: content pages, boxes and files, public reads and admin writes.
- CustomerApi: customer profile and address for self, plus admin customer CRUD.
- CustomerNewsletterApi: newsletter subscribe; update and delete handlers call nothing.
- CustomerReviewApi: reviews written about customers: list, create, update, delete.
- DefaultController: root endpoint returning application version and build time.
- FileUploadExceptionAdvice: handles file upload errors (inferred from the name).
- FilesController: serves static store files and protected digital product downloads.
- ImagesController: serves product, logo and content images, with a placeholder when missing.
- MarketPlaceApi: marketplace view and new store signup with email verification.
- MerchantStoreApi: admin store CRUD, child stores, branding, logo and languages.
- ModulesApi: lists integration modules (inferred from the name; not in entry points).
- OptinApi: admin creates opt-in definitions such as newsletters.
- OrderApi: checkout, customer and admin order lists, order details and status.
- OrderPaymentApi: payment init, transaction lists; capture, refund, authorize look empty.
- OrderShippingApi: shipping quotes for a cart.
- OrderStatusHistoryApi: admin reads and adds order status history.
- OrderTotalApi: computes cart totals with shipping and tax.
- PaymentApi: admin lists and configures payment modules.
- ProductApi: v1 product CRUD, listing, friendly URL lookup, category links.
- ProductApiV2: v2 product CRUD and listing built around variants.
- ProductAttributeOptionApi: admin options, option values, images and product attributes.
- ProductGroupApi: product groups: create, list, add or remove products, delete.
- ProductImageApi: upload, list, update and delete product images.
- ProductInventoryApi: admin product availability and stock records.
- ProductManufacturerApi: manufacturer reads and admin CRUD.
- ProductPriceApi: admin prices per product or inventory record.
- ProductPropertySetApi: admin option sets grouping options per product type.
- ProductRelationshipApi: lists related products.
- ProductReviewApi: product reviews: public list, admin create, update, delete.
- ProductTypeApi: admin CRUD for product types.
- ProductVariantApi: v2 admin CRUD for product variants (SKUs).
- ProductVariantGroupApi: v2 variant groups and their images.
- ProductVariationApi: v2 variations (option and value pairs) and variant price calculation.
- PublicConfigsApi: public store configuration flags for front ends.
- ReferencesApi: reference data: countries, zones, currencies, languages, measures.
- ResetCustomerPasswordApi: customer password reset request, token check and change.
- ResetUserPasswordApi: admin user password reset request, token check and change.
- RestErrorHandler: maps exceptions to HTTP status codes and JSON error bodies.
- SearchApi: product search and autocomplete.
- SearchToolsApi: admin trigger to rebuild the search index.
- SecurityApi: lists security groups and permissions.
- ShippingConfigurationApi: shipping modules, origin and package definitions.
- ShippingExpeditionApi: shipping expedition settings and ship-to countries.
- ShopErrorController: catch-all `/error` handler.
- ShoppingCartApi: cart create, read, modify, promo codes, item removal.
- StoreContactRESTController: legacy `/services` store info and contact form.
- SystemRESTController: legacy `/services` admin endpoints for modules and opt-ins.
- TaxClassApi: admin CRUD for tax classes.
- TaxRatesApi: admin CRUD for tax rates.
- UserApi: admin user CRUD, enable flag and password change.

=== entities ===
- AbstractUserConnection: base for social login connections (inferred from the name).
- AbstractUserConnectionWithCompositeKey: social login connection with a composite key; table `USERCONNECTION`.
- AuditSection: embedded created and modified dates and user for audited entities.
- Billing: embedded billing address with name, company, country and zone.
- Catalog: a named, store-specific set of categories.
- CatalogCategoryEntry: one category placed in a catalog.
- Category: a product category in a tree, per store.
- CategoryDescription: language-specific name and SEO text for a category.
- Content: a CMS page or box, per store.
- ContentDescription: language-specific text of a content page or box.
- Country: a country, identified by ISO code.
- CountryDescription: language-specific country name.
- CredentialsReset: password reset token and expiry held on a customer.
- CreditCard: embedded card details on an order.
- Currency: a currency available to stores.
- Customer: a shopper account per store, with addresses, groups and reviews.
- CustomerAttribute: a value chosen for a customer option.
- CustomerOptin: a customer's subscription to an opt-in such as a newsletter.
- CustomerOption: a store-defined extra customer field.
- CustomerOptionDescription: language-specific name of a customer option.
- CustomerOptionSet: links a customer option to its allowed values.
- CustomerOptionValue: a possible value of a customer option.
- CustomerOptionValueDescription: language-specific name of a customer option value.
- CustomerReview: a review written about a customer.
- CustomerReviewDescription: language-specific text of a customer review.
- Delivery: embedded shipping address with name, company, country and zone.
- DigitalProduct: a downloadable file attached to a product.
- FileHistory: record of file downloads or uploads (inferred from the name).
- GeoZone: a geographic grouping of zones.
- GeoZoneDescription: language-specific name of a geo zone.
- Group: a security group of users or customers with permissions.
- IntegrationModule: a payment or shipping module definition.
- Language: a language with code and sort order.
- Manufacturer: a product brand or maker, per store.
- ManufacturerDescription: language-specific manufacturer name and text.
- MerchantConfiguration: per-store key and value settings, including encrypted module configs.
- MerchantLog: per-store log entries, written by shipping quotes.
- MerchantStore: a store or retailer, with parent, languages, currency and address.
- Optin: a store-defined opt-in type such as a newsletter.
- Optionable: shared contract for option-like entities (inferred from the name).
- Order: a placed order with status, totals, addresses, payment and products.
- OrderAccount: a recurring or account-based order record (inferred from the name).
- OrderAccountProduct: a product line on an order account.
- OrderAttribute: an extra key and value on an order.
- OrderProduct: one product line on an order.
- OrderProductAttribute: an option chosen for an order line.
- OrderProductDownload: a download entitlement for a digital order line.
- OrderProductPrice: a price component of an order line.
- OrderStatusHistory: one status change on an order, with notify flag.
- OrderTotal: one total line on an order, such as subtotal, tax or shipping.
- Permission: a named permission assigned to groups.
- Product: a sellable item with SKU, dimensions, categories, images and variants.
- ProductAttribute: an option value attached to a product, selectable or display-only.
- ProductAvailability: stock and order limits for a product or variant, with prices.
- ProductDescription: language-specific product name, text and SEO fields.
- ProductDimensions: embedded length, width, height and weight.
- ProductImage: a product image or video URL with order and default flag.
- ProductImageDescription: language-specific text of a product image.
- ProductOption: an option such as size or color, per store.
- ProductOptionDescription: language-specific name of a product option.
- ProductOptionSet: a set of options and values tied to product types.
- ProductOptionValue: a value of an option, such as red or large.
- ProductOptionValueDescription: language-specific name of an option value.
- ProductPrice: a price for an availability record, with code and discount.
- ProductPriceDescription: language-specific price label and appender.
- ProductRelationship: links products to related products or named groups.
- ProductReview: a customer's review of a product.
- ProductReviewDescription: language-specific text of a product review.
- ProductType: a product classification, per store.
- ProductTypeDescription: language-specific name of a product type.
- ProductVariant: a v2 sellable variant of a product with its own SKU.
- ProductVariantGroup: a group of variants sharing images.
- ProductVariantImage: an image attached to a variant group.
- ProductVariantImageDescription: language-specific text of a variant image.
- ProductVariation: an option and value pair defining a variant.
- Quote: a stored shipping quote for a cart or order.
- RemoteUser: a user authenticated from an outside system (inferred from the name).
- ShippingOrigin: the store's ship-from address.
- ShoppingCart: a cart identified by code, optionally tied to a customer.
- ShoppingCartAttributeItem: an option chosen on a cart item.
- ShoppingCartItem: one product line in a cart, with quantity and price.
- SystemConfiguration: global key and value settings.
- SystemNotification: a system-wide notification message.
- TaxClass: a tax category applied to products.
- TaxRate: a tax rate for a class, country and zone.
- TaxRateDescription: language-specific name of a tax rate.
- Transaction: a payment transaction on an order, with type and amount.
- User: an admin user with groups and store.
- UserConnection: a social login connection; table `UserConnection`.
- UserConnectionPK: composite key of a user connection.
- Zone: a state or province within a country.
- ZoneDescription: language-specific name of a zone.
