=== README.md ===
# Shopizer fork: headless e-commerce backend

**Summary.** A Java 11, Spring Boot 2.5.12 e-commerce backend with a REST API. One deployment serves several merchant stores. Storefronts and admin consoles call it over JSON.

## What it is for
- Merchants manage catalog, content, tax, shipping, payment modules and users through `/api/v1/private/**` and `/api/v2/private/**`.
- Shoppers browse, search, fill carts, register and check out through public and `/api/v1/auth/**` endpoints.
- (inferred) Front ends live elsewhere. This repo serves JSON, images and files. A leftover redirect to `/admin/home.html` exists in `UserAuthenticationSuccessHandler`.

## Main capabilities
- Catalog: categories, products, variants, options, inventory, prices, manufacturers, reviews, product groups.
- Cart, checkout, orders and order status history.
- Payments through `PaymentModule` (7 implementations, including Stripe, Braintree, PayPal) and shipping through `ShippingQuoteModule` (6 implementations, including UPS, USPS, store pickup).
- Content pages, boxes and files, stored on local disk, Infinispan, S3 or Google Cloud Storage.
- Customers, admin users, groups, permissions, JWT login, password reset, newsletter opt-in.
- Product search through `SearchServiceImpl`; e-mail through SMTP or SES.

## Tech stack
- Java 11, Spring Boot 2.5.12: web MVC, data JPA, security, AOP, actuator.
- MySQL driver and H2; Ehcache and Infinispan; Drools/KIE rules; Freemarker mail templates; MapStruct; springfox Swagger; jjwt.

## Build and run
- Maven multi-module. Parent `shopizer` 3.2.5 has `sm-core-model`, `sm-core`, `sm-core-modules`, `sm-shop-model` and `sm-shop`.
- `ShopApplication.main` in `sm-shop` starts Spring Boot.
- Main config: `sm-shop/src/main/resources/application.properties` (port, Hibernate schema, upload limits, actuator exposure). The digest omits values.
- Tests use `application-test.properties` in `sm-shop` and `application.properties` in `sm-core`.
- Spring profiles, database URL and schema creation are not visible in the digest. Check them first.

## Start here
1. `sm-shop/.../application/ShopApplication.java`: the entry point.
2. `sm-shop/.../store/api/exception/RestErrorHandler.java`: how errors reach clients.
3. `sm-shop/.../utils/AuthorizationUtils.java`: how admin calls are authorised.
4. `sm-shop/.../store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java`: a typical facade.
5. `sm-shop/.../store/controller/order/facade/OrderFacadeImpl.java`: checkout logic.
6. `sm-core/.../services/common/generic/SalesManagerEntityServiceImpl.java`: the base of most services.
7. `sm-core/.../services/payments/PaymentServiceImpl.java`: how integration modules plug in.
8. `sm-core-model/.../catalog/product/Product.java`: the central entity.

=== architecture.md ===
# Architecture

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
- **Legacy controllers.** `FilesController` and `ImagesController` serve `/static/**` outside `/api`.
- **Stubs.** `ContentApi.addFolder` is a `DELETE` with an empty body. Payment authorize, capture and refund show no project calls.
- **Generic service.** `SalesManagerEntityServiceImpl.create` and `.update` only call `save`, though the interface comment says `create` may fire listeners.

## Limits of this view
Call resolution is 99%, but dependency-injection wiring, reflection and security configuration are not visible. 116 flows and 1157 types were cut for size.

=== flows.md ===
# Main flows

## Checkout (guest or registered)
**Summary.** Turns a cart into an order and a payment. Largest write path in the system.

- **Trigger:** `POST /api/v1/cart/{code}/checkout`, `OrderApi.checkout`. The logged-in twin is `POST /api/v1/auth/cart/{code}/checkout`; it uses `CustomerServiceImpl.getByNick` and skips steps 2-3.
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the customer input.
3. `CustomerFacadeImpl.populateCustomerModel` builds the customer; `CustomerServiceImpl.saveOrUpdate` saves it.
4. `OrderFacadeImpl.processOrder` fills the order, gets `ShippingQuoteServiceImpl.getShippingSummary`, runs `OrderServiceImpl.caculateOrderTotal`, then `OrderServiceImpl.processOrder`.
5. `ShoppingCartFacadeImpl.saveOrUpdateShoppingCart`, then `OrderFacadeImpl.notify` (`@Async`) sends mail.
6. `order.OrderFacadeImpl.orderConfirmation` builds the reply.

- **Writes:** CUSTOMER, ORDERS, ORDER_PRODUCT, ORDER_TOTAL, ORDER_STATUS_HISTORY, SHOPPING_CART*, SM_TRANSACTION and more. **Reads:** PRODUCT, TAX_RATE, SHIPPING_QUOTE, MERCHANT_CONFIGURATION.
- **Outside:** payment module (inferred inside `OrderServiceImpl.processOrder`), e-mail.
- **Failure:** exceptions go to `RestErrorHandler`. The customer is saved in step 3 before the order, so a failed order can leave a customer (inferred).

## Add or change cart items
**Summary.** Builds the cart a shopper later checks out.

- **Trigger:** `POST /api/v1/cart`, `PUT /api/v1/cart/{code}`, `DELETE /api/v1/cart/{code}/product/{sku}`, `POST /api/v1/cart/{code}/promo/{promo}`.
1. `ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode`.
2. `modifyCart` loads the cart with `getCartModel` and applies the change.
3. Delete: `removeShoppingCartItem`, `ShoppingCartServiceImpl.deleteShoppingCartItem`, `saveOrUpdate`.
4. Promo: `ShoppingCartServiceImpl.getByCode`, `SalesManagerEntityServiceImpl.save`.
5. `ReadableShoppingCartMapper.convert` builds the reply.

- **Writes:** SHOPPING_CART, SHOPPING_CART_ITEM, SHOPPING_CART_ATTR_ITEM. **Reads:** PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT.
- **Outside:** none.
- **Failure:** `ServiceRuntimeException` or `ResourceNotFoundException` becomes a 400 or 404 JSON error.

## Shipping quote
**Summary.** Prices delivery for a cart. Persists the quote, so it is not read-only.

- **Trigger:** `POST /api/v1/cart/{code}/shipping`, `OrderShippingApi.shipping`; `GET /api/v1/auth/cart/{code}/shipping` for logged-in users.
1. `ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` (cached) resolves the country.
3. `OrderFacadeImpl.getShippingQuote` calls `ShoppingCartServiceImpl.createShippingProduct` and `ShippingServiceImpl.getShippingQuote`.
4. `ShippingQuoteModule` implementations compute options (6 exist).
5. `OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` shape the reply.

- **Writes:** SHIPPING_QUOTE, MERCHANT_LOG, SHOPPING_CART*. **Reads:** COUNTRY, SHIPING_ORIGIN, MODULE_CONFIGURATION, MERCHANT_CONFIGURATION.
- **Outside:** carrier services for UPS and USPS (inferred).
- **Failure:** not visible; likely `ServiceException` mapped by `RestErrorHandler` (inferred).

## Payment initialisation
**Summary.** Asks the chosen payment provider to open a transaction for a cart.

- **Trigger:** `POST /api/v1/cart/{code}/payment/init`, `OrderPaymentApi.init`.
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `PersistablePaymentPopulator.populate` reads the payment input.
3. `PaymentServiceImpl.initTransaction` uses `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` runs in one of 7 implementations.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` builds the reply.

- **Writes:** SM_TRANSACTION, SHOPPING_CART*. **Reads:** MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT.
- **Outside:** the payment provider.
- **Failure:** not visible in the digest. Provider errors surface as exceptions from the module (inferred).

## Customer registration and login
**Summary.** Creates a shopper account and returns a JWT.

- **Trigger:** `POST /api/v1/customer/register`, `AuthenticateCustomerApi.register`; login is `POST /api/v1/customer/login`.
1. `CustomerFacadeImpl.checkIfUserExists` rejects duplicates.
2. `registerCustomer` calls `getCustomerModel`, then `CustomerServiceImpl.saveOrUpdate`. `CustomerPopulator` encodes the password.
3. `AuthenticationManager.authenticate` and `UserDetailsService.loadUserByUsername` run.
4. `JWTTokenUtil.generateToken` signs the token.

- **Writes:** CUSTOMER, CUSTOMER_ATTRIBUTE. **Reads:** COUNTRY, ZONE, LANGUAGE, SM_GROUP, CUSTOMER_OPTION. Login only reads.
- **Outside:** none.
- **Failure:** a bad login throws from `AuthenticationManager` (handler not shown).

## Create or update a product (admin)
**Summary.** Saves a product with descriptions, images, prices and relations in one call.

- **Trigger:** `POST /api/v1/private/product`, `PUT /api/v1/private/product/{id}`; v2 is `POST /api/v2/private/product`.
1. `ProductCommonFacadeImpl.saveProduct` loads existing data via `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` maps the request onto the entity.
3. `ProductServiceImpl.saveProduct` persists it.
4. A product event is published; `IndexProductEventListener.productOfEvent` reloads the product for search indexing (inferred wiring).

- **Writes:** PRODUCT, PRODUCT_DESCRIPTION, PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, PRODUCT_IMAGE and more. **Reads:** CATEGORY, MANUFACTURER, PRODUCT_TYPE, LANGUAGE.
- **Outside:** search index.
- **Failure:** `productOfEvent` wraps errors in `RuntimeException`. If the product is missing it prints "Product not loaded".

## Delete a category or product
**Summary.** Destructive. Deletes cascade to many tables.

- **Trigger:** `DELETE /api/v1/private/category/{id}`; `DELETE /api/v1/private/product/{id}`.
1. Category: `UserFacadeImpl.authenticatedUser`, then `authorizedGroup`.
2. `CategoryFacadeImpl.deleteCategory` loads the category (`getOne`) and deletes it.
3. Product: `ProductCommonFacadeImpl.deleteProduct` calls `getById`, then `SalesManagerEntityService.delete`.
4. `SalesManagerEntityServiceImpl.delete` calls `repository.delete(entity)`; JPA cascades do the rest.

- **Writes:** category delete touches CATEGORY, PRODUCT, PRODUCT_PRICE, PRODUCT_REVIEW, PRODUCT_IMAGE and more. Product delete touches the same PRODUCT_* tables.
- **Outside:** stored image files are not mentioned in this flow.
- **Failure:** not visible.

## Update order status (admin)
**Summary.** Moves an order to a new status and records history.

- **Trigger:** `PUT /api/v1/private/orders/{id}/status`, `OrderApi.updateOrderStatus`.
1. `AuthorizationUtils.authenticatedUser`, then `authorizeUser`.
2. `OrderServiceImpl.getOrder` loads the order.
3. `OrderFacadeImpl.updateOrderStatus` builds a message with `LabelUtils.getMessage`.
4. It sets `OrderStatusHistory.setCustomerNotified(0)`.
5. `OrderServiceImpl.addOrderStatusHistory` saves it.

- **Writes:** ORDERS and child order tables. **Reads:** MERCHANT_STORE, USERS.
- **Outside:** the e-mail helper `EmailTemplatesUtils.sendUpdateOrderStatusEmail` exists but is not in this tree.
- **Failure:** `ServiceException.printStackTrace` appears in this tree. The error is probably printed, not returned (inferred).

## Configure a payment module
**Summary.** Stores a merchant's payment provider keys, encrypted.

- **Trigger:** `POST /api/v1/private/modules/payment`, `PaymentApi.configure`.
1. `PaymentServiceImpl.getPaymentMethods` lists known modules.
2. `getPaymentModulesConfigured` reads current settings.
3. `savePaymentModuleConfiguration` calls `PaymentModule.validateModuleConfiguration`.
4. It decrypts old values (`EncryptionImpl.decrypt`) and parses them with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. It sets key `PAYMENT_MODULES`, serialises, encrypts, and calls `MerchantConfigurationServiceImpl.saveOrUpdate`.

- **Writes:** MERCHANT_CONFIGURATION. **Reads:** MODULE_CONFIGURATION.
- **Outside:** none.
- **Failure:** the loader wraps any error in `ServiceException`.

=== risks.md ===
# Risks

**Summary.** The biggest risks are money-path atomicity, scattered authorisation and an error handler that can crash. Several write paths are destructive or hidden.

1. **Checkout atomicity.** `OrderFacadeImpl.processOrder` and `OrderServiceImpl.processOrder` write about 14 tables and likely call a payment provider. The digest shows no transaction here. A failure can leave a customer, a half order or a charge without an order (inferred).
2. **Authorisation is manual and uneven.** `MerchantStoreApi.validateUserPermission` carries a TODO "Spring Security should be used". Product, manufacturer and tax flows show no authorise call in the static tree. Security config is not visible, so check it.
3. **Cross-store access.** `SalesManagerEntityService.getById` and `.delete` take only an id. `ProductApi.delete`, `ProductManufacturerApi.delete` and `ProductImageApi.deleteImage` call them directly. Store ownership checks are not shown.
4. **Error handler can fail.** `RestErrorHandler.handleServiceException(Exception)` calls `Objects.requireNonNull(exception.getCause())`. The `ServiceRuntimeException` handler reads `getCause()` without a check. An error with no cause raises a new error.
5. **Cascading deletes.** `CategoryApi.delete` writes PRODUCT and 13 more tables. `SalesManagerEntityServiceImpl.delete` calls `repository.delete` for 25 services. One category delete can remove products, reviews and prices.
6. **Payment secrets.** `PaymentServiceImpl.savePaymentModuleConfiguration` encrypts keys with `EncryptionImpl`. Key storage is not visible. `ConfigurationModulesLoader.loadIntegrationConfigurations` tests `integrationKeys` before reading `integrationOptions`, so options are dropped or fail when keys are absent.
7. **GET calls that write.** `GET /api/v1/cart/{code}`, `.../total` and `.../shipping` write cart rows; shipping also writes SHIPPING_QUOTE and MERCHANT_LOG. Caches, retries and crawlers can trigger writes.
8. **Unfinished endpoints.** `OrderPaymentApi.authorizePayment`, `capturePayment`, `refundPayment`, `ContentApi.addFolder` and `ContentApi.updatePage` (`PUT /content/{id}`) show no project calls. Refund and capture may not work. The digest cannot say.
9. **Fragile product conversion.** `ReadableProductPopulator.populate` is about 490 lines with old commented code. It can throw on a null `getProductQuantity()`, an empty manufacturer description set, or missing option descriptions. Every error becomes `ConversionException`.
10. **Duplicate versions and dated stack.** Two order facades, two customer facades, v1 and v2 product APIs, and two `PATCH /api/v1/private/product/{id}` mappings (`changeProductOrder`, `update`). Spring Boot 2.5.12, Java 11, springfox 2 and AWS SDK v1 are old (inferred: unsupported).

## Questions for the previous team
- Is checkout wrapped in one transaction, and where? What happens if payment succeeds but order save fails?
- Which layer enforces store ownership on id-based endpoints, and where is the security configuration?
- Which payment and shipping modules are used in production? Are the rest safe to remove?
- Do authorize, capture and refund work? If so, where do they live?
- How is the encryption key for module configuration stored and rotated?
- Which Spring profiles and databases do you run? Who creates the schema?
- Should the two `PATCH /api/v1/private/product/{id}` mappings both exist? How are they told apart?
- Is v1 of the product and order APIs still used by clients?

=== controllers ===
- AbstractController: (inferred) shared base class with common helpers for API controllers.
- AuthenticateCustomerApi: shopper register, login, token refresh and password change.
- AuthenticateUserApi: admin user login and token refresh.
- CacheApi: clears cached data for one store.
- CatalogApi: admin management of catalogs and their entries.
- CategoryApi: public category reads; admin create, update, move, hide and delete.
- ConfigurationsApi: lists payment and shipping configurations (no project calls found).
- ContactApi: sends a store contact e-mail from a shopper form.
- ContentAdministrationApi: admin file browser: list, upload, rename, remove and download content images.
- ContentApi: pages and boxes: public reads, admin create, update, delete, plus file upload.
- CustomerApi: customer profile, address and admin customer management.
- CustomerNewsletterApi: newsletter sign-up; update and delete show no project calls.
- CustomerReviewApi: reviews written about customers.
- DefaultController: returns application version and build time at the root.
- FileUploadExceptionAdvice: (inferred) turns upload-size errors into API error replies.
- FilesController: serves store static files and admin digital product downloads.
- ImagesController: serves store and product images with size options.
- MarketPlaceApi: marketplace view of a store and store signup.
- MerchantStoreApi: create, read, update and delete stores, child stores and logos.
- ModulesApi: (inferred) lists available payment and shipping integration modules.
- OptinApi: admin creation of opt-in definitions.
- OrderApi: checkout, order lists, order detail and admin order updates.
- OrderPaymentApi: payment init, transaction history and capture, authorize, refund endpoints.
- OrderShippingApi: shipping options for a cart.
- OrderStatusHistoryApi: reads and adds order status history.
- OrderTotalApi: order total for a cart including shipping and tax.
- PaymentApi: admin list and configure payment modules.
- ProductApi: v1 product reads, admin writes, category links and existence check.
- ProductApiV2: v2 product API with variants and inventory.
- ProductAttributeOptionApi: product options, option values and product attributes CRUD.
- ProductGroupApi: product groups such as featured items.
- ProductImageApi: list, upload and delete product images.
- ProductInventoryApi: stock records per product or SKU.
- ProductManufacturerApi: manufacturer reads and admin writes.
- ProductPriceApi: prices attached to products and inventory.
- ProductPropertySetApi: option sets tied to product types.
- ProductRelationshipApi: related products.
- ProductReviewApi: product reviews.
- ProductTypeApi: product types CRUD.
- ProductVariantApi: variants of a product (v2).
- ProductVariantGroupApi: groups of variants and their images (v2).
- ProductVariationApi: variation definitions and variant calculation (v2).
- PublicConfigsApi: public store configuration for front ends.
- ReferencesApi: countries, currencies, languages, measures and zones.
- ResetCustomerPasswordApi: customer password reset request, verify and change.
- ResetUserPasswordApi: admin user password reset request, verify and change.
- RestErrorHandler: maps exceptions to JSON error replies with HTTP status codes.
- SearchApi: product search and autocomplete.
- SearchToolsApi: admin trigger to rebuild the search index.
- SecurityApi: lists security groups and permissions.
- ShippingConfigurationApi: shipping modules, origin and package definitions.
- ShippingExpeditionApi: shipping expedition settings and ship-to countries.
- ShopErrorController: catch-all handler for `/error`.
- ShoppingCartApi: create, read, change and delete carts and cart items.
- StoreContactRESTController: public store details and contact form.
- SystemRESTController: internal endpoints for modules and opt-ins.
- TaxClassApi: tax classes CRUD.
- TaxRatesApi: tax rates CRUD.
- UserApi: admin users CRUD, enable, password and profile.

=== entities ===
- AbstractUserConnection: (inferred) base for social login connection records.
- AbstractUserConnectionWithCompositeKey: (inferred) social connection base with composite key, table USERCONNECTION.
- AuditSection: (inferred) embedded creation and modification dates and user.
- Billing: billing address embedded in customers and orders.
- Catalog: named product catalog of a store (table CATALOG).
- CatalogCategoryEntry: link between a catalog and a category (CATALOG_ENTRY).
- Category: node in the category tree, with parent and lineage.
- CategoryDescription: per-language category name and URL.
- Content: page or box of store content.
- ContentDescription: per-language content text and title.
- Country: country reference record.
- CountryDescription: per-language country name.
- CredentialsReset: (inferred) password reset token and expiry on a customer.
- CreditCard: (inferred) card details carried with an order.
- Currency: currency reference record.
- Customer: shopper account with addresses, groups and reviews.
- CustomerAttribute: value of a custom customer option.
- CustomerOptin: customer's newsletter or opt-in subscription.
- CustomerOption: definition of a custom customer field.
- CustomerOptionDescription: per-language name of a customer option.
- CustomerOptionSet: links customer options to option values.
- CustomerOptionValue: allowed value of a customer option.
- CustomerOptionValueDescription: per-language name of a customer option value.
- CustomerReview: review given by one customer about another.
- CustomerReviewDescription: per-language review text.
- Delivery: shipping address embedded in customers and orders.
- DigitalProduct: downloadable file attached to a product.
- FileHistory: (inferred) record of uploaded file events.
- GeoZone: geographic zone group.
- GeoZoneDescription: per-language geo zone name.
- Group: security group; assigned to users and customers.
- IntegrationModule: available payment or shipping module definition (MODULE_CONFIGURATION).
- Language: supported language of the platform.
- Manufacturer: product brand or maker.
- ManufacturerDescription: per-language manufacturer name and text.
- MerchantConfiguration: per-store setting or module configuration, stored as key and value.
- MerchantLog: per-store log entries, written during shipping quotes.
- MerchantStore: a store, possibly with parent and child stores.
- Optin: opt-in campaign definition of a store.
- Optionable: (inferred) shared base for product and customer option types.
- Order: purchase with totals, addresses, status and payment info.
- OrderAccount: (inferred) account record linked to an order.
- OrderAccountProduct: (inferred) product line linked to an order account.
- OrderAttribute: extra key and value on an order.
- OrderProduct: product line copied into an order.
- OrderProductAttribute: option chosen for an order line.
- OrderProductDownload: download link for a digital order line.
- OrderProductPrice: price breakdown of an order line.
- OrderStatusHistory: dated status change on an order.
- OrderTotal: subtotal, tax, shipping or other total line.
- Permission: named right granted to groups.
- Product: sellable item with prices, images, categories, variants and attributes.
- ProductAttribute: option value assigned to a product.
- ProductAvailability: stock, dates and prices per product, variant or store.
- ProductDescription: per-language product name and text.
- ProductDimensions: (inferred) embedded length, width, height and weight.
- ProductImage: image or video attached to a product.
- ProductImageDescription: per-language image text.
- ProductOption: selectable option or property name, such as size.
- ProductOptionDescription: per-language option name.
- ProductOptionSet: set of options and values for a product type.
- ProductOptionValue: possible value of an option, such as large.
- ProductOptionValueDescription: per-language option value name.
- ProductPrice: price of a product in an availability record.
- ProductPriceDescription: per-language price label.
- ProductRelationship: link between products, such as a group or related item.
- ProductReview: customer review of a product.
- ProductReviewDescription: per-language review text.
- ProductType: category of product with its own option sets.
- ProductTypeDescription: per-language product type name.
- ProductVariant: sellable combination of variations with its own SKU.
- ProductVariantGroup: group of variants sharing images.
- ProductVariantImage: image tied to a variant group.
- ProductVariantImageDescription: per-language variant image text.
- ProductVariation: option and value pair used to build variants.
- Quote: saved shipping quote for an order (SHIPPING_QUOTE).
- RemoteUser: (inferred) external-provider user identity for social login.
- ShippingOrigin: store address that parcels ship from.
- ShoppingCart: open cart identified by a code.
- ShoppingCartAttributeItem: option chosen for a cart item.
- ShoppingCartItem: product line inside a cart.
- SystemConfiguration: platform-wide setting.
- SystemNotification: platform notice record.
- TaxClass: tax category assigned to products.
- TaxRate: tax percentage by zone, country and class.
- TaxRateDescription: per-language tax rate name.
- Transaction: payment transaction tied to an order (SM_TRANSACTION).
- User: admin user of a store with groups.
- UserConnection: (inferred) social login link between a user and a provider.
- UserConnectionPK: (inferred) composite key of a social connection.
- Zone: state or province within a country.
- ZoneDescription: per-language zone name.
