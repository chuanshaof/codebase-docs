=== overview.one_line ===
An open-source e-commerce backend: catalog, carts, checkout, payments and store administration over a REST API.

=== overview.what_it_does ===
It stores products, prices, stock, customers, carts, orders, payments and web content for one or more shops. A storefront uses its API to browse, fill a cart and check out. An admin tool uses it to manage the catalog, orders, tax, shipping and payment settings. It also serves product images, sends emails and feeds a product search index.

=== overview.users ===
- Shoppers, through a storefront app: browse products, manage a cart, register, log in, check out, view their orders.
- Store administrators: manage products, categories, content, customers, orders, tax, shipping and payment modules under `/api/v1/private/`.
- Superadmins: work across all stores; `AuthorizationUtils.authorizeUser` skips the store check for `Constants.GROUP_SUPERADMIN`.
- New merchants: sign up a store through `POST /api/v1/store/signup` and verify it by token.
- Browsers and email clients: load product images and static files from `/static/` URLs.
- Operations: read the version from `GET /` and health from the actuator endpoints configured in `application.properties`.

=== overview.called_by ===
Storefront and admin web clients over REST; browsers fetching images and files.

=== overview.system ===
One Spring Boot web application (`sm-shop`) with a REST API and a relational database.

=== overview.uses ===
- Database: MySQL in most profiles; H2 for tests and the docker profile.
- Payments: Braintree, Stripe, PayPal, Beanstream and money order modules behind `PaymentModule`.
- Shipping quotes: UPS, USPS, store pickup, weight and distance rules behind `ShippingQuoteModule`; Canada Post starter dependency.
- Mail: Spring `JavaMailSender` or Amazon SES, with Freemarker templates (`DefaultEmailSenderImpl`, `SESEmailSenderImpl`).
- Files: Amazon S3, Google Cloud Storage, Infinispan or local disk for images and content files.
- Search: OpenSearch through `SearchModule`, called from `SearchServiceImpl`.
- Rules: Drools, loaded by `DroolsBeanFactory`.
- Geolocation: MaxMind GeoIP2 in `GeoLocationImpl`.

=== overview.features ===
- Product catalog with options, variants, prices and stock
- Categories, manufacturers, catalogs and product groups
- Shopping cart with promo codes
- Checkout with shipping quotes, tax and order totals
- Payment start, plus capture and refund endpoints
- Customer accounts, reviews and newsletter opt-in
- Web content: pages, boxes, images and files
- Several stores with admin users, groups and permissions

=== overview.terms ===
- salesmanager: the old product name; it is the root Java package `com.salesmanager`, not a business role.
- Readable / Persistable: API model pairs; Readable is what the API returns, Persistable is what a client sends to save (inferred from `ReadableCatalogMapper`, `PersistableCatalogMapper`).
- Populator / Mapper: two generations of entity-to-API converters, both still used, such as `ReadableProductPopulator` and `ReadableProductMapper`.
- Availability / inventory: the API says inventory; the entity `ProductAvailability` holds quantity, order limits and prices per SKU.
- Variation / variant: `ProductVariation` is an option-value pair; `ProductVariant` is a sellable SKU of a product (inferred).
- Property set: the API path `/product/property/set` stores `ProductOptionSet` records grouping options for a product type.
- Optin: a consent type (`Optin`) and a customer's sign-up to it (`CustomerOptin`), used for the newsletter.
- Expedition: used in `ShippingExpeditionApi`; unclear from the code, ask the team.

=== overview.modules ===
- `sm-core-model`: JPA entities and shared core model classes.
- `sm-core`: business services, repositories, file storage backends, payment and shipping integrations.
- `sm-core-modules`: shared module contracts and constants for integrations (inferred).
- `sm-shop-model`: REST request and response models (Readable and Persistable classes).
- `sm-shop`: the Spring Boot app: controllers, facades, mappers, populators, security and email utilities.
- `com.salesmanager.shop.store.api.v1` and `v2`: REST controllers by API version.
- `com.salesmanager.core.business.modules.integration`: payment and shipping provider implementations.
- `com.salesmanager.core.business.modules.cms`: content and image storage on S3, GCP, Infinispan or local disk.

=== overview.start_files ===
- `sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java`: the application entry point.
- `sm-shop/src/main/resources/application.properties`: main configuration, actuator and upload limits.
- `sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java`: checkout, order totals and shipping quotes.
- `sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java`: generic base that most services and saves go through.

=== architecture.summary ===
Five Maven modules split entities, core business logic, API models and the web app. A request reaches a controller in `sm-shop`, which receives the store and language, calls a facade, which calls `sm-core` services. Services extend a generic base over Spring Data repositories. Mappers or populators turn entities into Readable API objects.

=== architecture.layers ===
- Controllers: REST endpoints in `com.salesmanager.shop.store.api.v1` and `v2`. Paths with `/private/` are admin, `/auth/` need a logged-in customer, the rest are public.
- Facades: in `sm-shop`, they orchestrate services and convert models. Two generations share names, such as `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`; check the package before editing.
- Services: business logic in `sm-core` under `com.salesmanager.core.business.services`. Most extend `SalesManagerEntityServiceImpl`, whose `save` calls `saveAndFlush` at once.
- Repositories: Spring Data JPA in `sm-core`, many with JPQL queries. Most lookups take a `MerchantStore`, which scopes the data a call sees.
- Mappers and populators: in `sm-shop`, they convert entities to Readable models and back. Populators need setters such as `setimageUtils` called first, or validation fails.
- Integration modules: payment and shipping providers in `sm-core`. Their per-store settings are stored encrypted, as JSON, in `MERCHANT_CONFIGURATION`.
- File storage: one content interface with S3, GCP, Infinispan and local implementations in `modules.cms`. Which backend runs is chosen by configuration (inferred).
- Entities: JPA classes in `sm-core-model`. Text lives in separate per-language description tables, such as `PRODUCT_DESCRIPTION`.

=== architecture.cross_cutting ===
- Security: JWT tokens issued and refreshed by `JWTTokenUtil`; separate admin and customer authentication providers.
- Authorization: admin calls check group, then store ownership, in `AuthorizationUtils`; some controllers check by hand, like `MerchantStoreApi`.
- Error handling: `RestErrorHandler` turns exceptions into a JSON error with status 400, 401, 404 or 500.
- Transactions: cart service reads are transactional; the generic `SalesManagerEntityServiceImpl.save` flushes immediately on every save.
- Caching: `CacheUtils` wraps the Spring cache; country and language lookups are cached; `CacheApi` clears a store's entries.
- Events: product changes publish Spring events from `PublishProductAspect`; `IndexProductEventListener` updates the search index.
- Async work: emails go out asynchronously, as in `EmailTemplatesUtils.sendContactEmail` and the order notification.
- Secrets: payment and shipping module keys are encrypted by `EncryptionImpl` before being saved.

=== architecture.feature_map ===
- Products: `ProductApi`, `ProductApiV2`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`
- Options and attributes: `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOption`, `ProductAttribute`
- Variants: `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`, `ProductVariation`
- Stock and prices: `ProductInventoryApi`, `ProductPriceApi`, `ProductInventoryFacadeImpl`, `ProductAvailability`, `ProductPrice`
- Categories: `CategoryApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `Category`
- Catalogs and groups: `CatalogApi`, `CatalogFacadeImpl`, `ProductGroupApi`, `Catalog`, `ProductRelationship`
- Cart: `ShoppingCartApi`, `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`
- Checkout and orders: `OrderApi`, `facade.OrderFacadeImpl`, `OrderServiceImpl`, `Order`
- Payments: `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `Transaction`
- Shipping: `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingServiceImpl`, `Quote`
- Tax: `TaxClassApi`, `TaxRatesApi`, `TaxClass`, `TaxRate`
- Customers: `CustomerApi`, `AuthenticateCustomerApi`, `facade.CustomerFacadeImpl`, `Customer`
- Content: `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`
- Stores: `MerchantStoreApi`, `StoreFacadeImpl`, `MerchantStoreServiceImpl`, `MerchantStore`
- Admin users and permissions: `UserApi`, `SecurityApi`, `UserFacadeImpl`, `User`, `Group`, `Permission`

=== architecture.exceptions ===
- `ContentApi.addFolder`: mapped to DELETE `/api/v1/content/folder`, answers 201 Created, and its body is empty.
- `OrderPaymentApi`: `authorizePayment`, `capturePayment` and `refundPayment` show no project calls in the digest (inferred stubs).
- `CustomerNewsletterApi`: `update` and `delete` show no project calls, so they probably do nothing (inferred).
- `ProductApi`: `changeProductOrder` and `update` are both mapped to PATCH `/api/v1/private/product/{id}`.
- `facade.OrderFacadeImpl` / `order.OrderFacadeImpl`: two facades with one name; checkout calls both.
- `MerchantStoreApi.validateUserPermission`: hand-written store check; its own TODO says Spring Security should do it.
- `SystemRESTController`, `StoreContactRESTController`: older `/services/` URL scheme living beside `/api/v1`.
- `ShoppingCartApi.getByCode`: a GET that writes cart tables, per the data access analysis.

=== flows ===
Flow: Checkout as a logged-in customer
Trigger: POST /api/v1/auth/cart/{code}/checkout -> `OrderApi.checkout`
Steps:
1. `CustomerServiceImpl.getByNick` loads the logged-in customer.
2. `ShoppingCartServiceImpl.getByCode` loads the cart and its items.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` and `OrderServiceImpl.caculateOrderTotal` add shipping, tax and totals.
5. `PersistablePaymentPopulator.populate` reads the payment; `OrderServiceImpl.processOrder` saves the order and runs payment (inferred).
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `facade.OrderFacadeImpl.notify` sends the email asynchronously.
7. `order.OrderFacadeImpl.orderConfirmation` builds the confirmation response.
Reads: `COUNTRY`, `CURRENCY`, `LANGUAGE`, `MERCHANT_CONFIGURATION`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `ZONE`.
Writes: `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART`, `CUSTOMER` and related order tables.
Outside calls: the payment provider through `PaymentModule` (inferred); mail through the email service.
On failure: exceptions reach `RestErrorHandler`; whether order and payment roll back together is not visible in the digest.

Flow: Guest checkout
Trigger: POST /api/v1/cart/{code}/checkout -> `OrderApi.checkout`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the supplied credentials.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds a customer and saves it through `CustomerServiceImpl.saveOrUpdate`.
4. `facade.CustomerFacadeImpl.checkIfUserExists` checks the user name in this store.
5. `facade.OrderFacadeImpl.processOrder` runs the same order path as the logged-in checkout.
6. `order.OrderFacadeImpl.orderConfirmation` returns the confirmation.
Reads: same as logged-in checkout, plus `CUSTOMER_OPTION`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, the order tables, `SM_TRANSACTION` and the cart tables.
Outside calls: payment provider (inferred) and order email.
On failure: errors become JSON through `RestErrorHandler`. A customer row may already be saved when the order fails (inferred).

Flow: Start a payment
Trigger: POST /api/v1/cart/{code}/payment/init -> `OrderPaymentApi.init`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `PersistablePaymentPopulator.populate` turns the request into a payment.
3. `PaymentServiceImpl.initTransaction` finds configured modules with `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the chosen provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` formats the amount with `PricingServiceImpl.getDisplayAmount`.
Reads: `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Writes: `SM_TRANSACTION` and the cart tables.
Outside calls: the payment provider's API.
On failure: provider errors surface as exceptions to `RestErrorHandler`; no retry is visible.

Flow: Add to and change a cart
Trigger: POST /api/v1/cart -> `ShoppingCartApi.addToCart`; PUT /api/v1/cart/{code} -> `ShoppingCartApi.modifyCart`
Steps:
1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode` when none exists.
2. It adds the item and returns `readableShoppingCart`.
3. For changes, `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `getCartModel` and updates the items.
4. A promo code goes through POST /api/v1/cart/{code}/promo/{promo}, saved with `SalesManagerEntityServiceImpl.save`.
5. `ReadableShoppingCartMapper.convert` builds the response.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: none.
On failure: unknown products or carts raise exceptions mapped by `RestErrorHandler`, often to 404 via `ResourceNotFoundException`.

Flow: Shipping quote for a cart
Trigger: POST /api/v1/cart/{code}/shipping -> `OrderShippingApi.shipping`
Steps:
1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` resolves the delivery country, cached.
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules for options.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the answer.
6. `LabelUtils.getMessage` adds translated labels.
Reads: `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG` and the cart tables.
Outside calls: carrier APIs such as `UPSShippingQuote` and `USPSShippingQuote`, when configured.
On failure: carrier errors are probably logged to `MERCHANT_LOG` (inferred from the write); the rest goes to `RestErrorHandler`.

Flow: Customer registration and login
Trigger: POST /api/v1/customer/register -> `AuthenticateCustomerApi.register`; POST /api/v1/customer/login -> `AuthenticateCustomerApi.authenticate`
Steps:
1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects a user name already used in this store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the customer with `getCustomerModel` and saves it with `CustomerServiceImpl.saveOrUpdate`.
3. Spring's `AuthenticationManager.authenticate` checks the password.
4. `UserDetailsService.loadUserByUsername` loads the account.
5. `JWTTokenUtil.generateToken` returns a JWT.
Reads: `COUNTRY`, `CUSTOMER_OPTION`, `LANGUAGE`, `SM_GROUP`, `ZONE`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: none in the flow.
On failure: a bad password fails in `AuthenticationManager.authenticate`; the response mapping is not visible in the digest.

Flow: Create or update a product
Trigger: POST /api/v1/private/product -> `ProductApi.create`; PUT /api/v1/private/product/{id} -> `ProductApi.update`
Steps:
1. `ProductCommonFacadeImpl.saveProduct` loads any existing product with `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` copies the request onto the entity.
3. `ProductServiceImpl.saveProduct` saves the product and its children.
4. Product events are published, and `IndexProductEventListener` updates the search index (inferred from the events setup).
Reads: `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
Writes: `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_ATTRIBUTE`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_IMAGE`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT` and description tables.
Outside calls: OpenSearch through `SearchServiceImpl` (inferred).
On failure: mapping errors raise `ConversionRuntimeException`, which `RestErrorHandler` returns as 400.

Flow: Configure a payment module
Trigger: POST /api/v1/private/modules/payment -> `PaymentApi.configure`
Steps:
1. `PaymentServiceImpl.getPaymentMethods` lists available modules through `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads the current store settings.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` runs `PaymentModule.validateModuleConfiguration`.
4. It decrypts existing settings with `EncryptionImpl.decrypt` and parses them with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. It writes JSON with `ConfigurationModulesLoader.toJSONString`, encrypts it, and saves with `MerchantConfigurationServiceImpl.saveOrUpdate`.
Reads: `MODULE_CONFIGURATION`.
Writes: `MERCHANT_CONFIGURATION`.
Outside calls: none.
On failure: validation errors from the module stop the save; parse errors become `ServiceException`.

Flow: Change an order's status
Trigger: PUT /api/v1/private/orders/{id}/status -> `OrderApi.updateOrderStatus`
Steps:
1. `AuthorizationUtils.authenticatedUser` and `AuthorizationUtils.authorizeUser` check the admin's group and store.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds a status history entry with a translated message.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.
Reads: `MERCHANT_STORE`, `USERS`.
Writes: `ORDERS`, `ORDER_STATUS_HISTORY`, `ORDER_TOTAL`, `ORDER_PRODUCT` and related order tables.
Outside calls: none visible; the customer is marked not notified.
On failure: `updateOrderStatus` calls `ServiceException.printStackTrace`, so some save errors may be swallowed.

Flow: Customer password reset
Trigger: POST /api/v1/customer/password/reset/request -> `ResetCustomerPasswordApi.passwordResetRequest`
Steps:
1. `customer.CustomerFacadeImpl.requestPasswordReset` finds the customer with `CustomerServiceImpl.getByNick`.
2. It sets a token expiry with `DateUtil.addDaysToCurrentDate` and saves the customer.
3. `FilePathUtils.buildBaseUrl` builds the link; `resetPasswordRequest` emails it asynchronously.
4. GET /api/v1/customer/{store}/reset/{token} verifies the token via `verifyCustomerLink`.
5. POST /api/v1/customer/{store}/password/{token} encodes the new password with `PasswordEncoder.encode` and saves.
Reads: `MERCHANT_CONFIGURATION`, `CUSTOMER`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: mail through SMTP or SES.
On failure: email errors happen asynchronously, so the caller sees success either way (inferred).

=== risks ===
Risk: Error handler can fail on the error itself
Where: `RestErrorHandler.handleServiceException`
Why: The generic handler calls `Objects.requireNonNull(exception.getCause())`, so any exception without a cause crashes the handler and loses the real error.

Risk: Internal error details sent to clients
Where: `RestErrorHandler.handleServiceException`
Why: The 500 and 400 handlers return the root cause message, which can expose SQL, class names or file paths to callers.

Risk: Refund, capture and authorize may do nothing
Where: `OrderPaymentApi.refundPayment`
Why: The digest shows no project calls for these three endpoints, so admins may believe money moved when it did not.

Risk: Deleting a category deletes products
Where: `CategoryApi.delete`
Why: Its data access lists writes to `PRODUCT`, `PRODUCT_PRICE`, `PRODUCT_REVIEW` and more, so one admin click may remove many products.

Risk: Store boundaries checked unevenly
Where: `CatalogApi.createCatalog`
Why: Some admin flows call `AuthorizationUtils.authorizeUser`, others show no store check; isolation then depends on security config not visible here.

Risk: Read requests write to the database
Where: `ShoppingCartApi.getByCode`
Why: GET cart, total and shipping calls write cart and quote tables, so retries, crawlers or caches can change data.

Risk: Order status save errors swallowed
Where: `facade.OrderFacadeImpl.updateOrderStatus`
Why: It calls `ServiceException.printStackTrace`, so a failed history save may still return success to the admin.

Risk: Two routes on one URL
Where: `ProductApi.changeProductOrder`
Why: It and `ProductApi.update` both map PATCH `/api/v1/private/product/{id}`; one may be unreachable or startup may fail.

Risk: Product reads fail on incomplete data
Where: `ReadableProductPopulator.populate`
Why: It calls `getProductQuantity().intValue()` and owner billing fields without null checks, so one bad row breaks product pages.

Risk: Payment options parsed under the wrong check
Where: `ConfigurationModulesLoader.loadIntegrationConfigurations`
Why: It reads `integrationOptions` when `integrationKeys` is present, so module options can be lost or cause class cast errors.

=== risks.questions ===
- What does "expedition" mean in `ShippingExpeditionApi`, compared with shipping configuration?
- Are `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` meant to be unfinished, and how are refunds done today?
- Which file storage backend, mail sender and payment modules run in production?
- Which Spring profile and database run in production, and how is the schema created and migrated?
- How are store boundaries enforced for `/api/v1/private/` endpoints that never call `AuthorizationUtils`?
- Is the OpenSearch index required, and when should `SearchToolsApi.contact` be used to rebuild it?
- Do any clients still call the `/services/` endpoints in `SystemRESTController` and `StoreContactRESTController`?
- Is the v2 variant model replacing v1 options and attributes, and which one do current clients use?

=== controllers ===
- AbstractController: shared base for web controllers (inferred; not in the entry-point table).
- AuthenticateCustomerApi: customer register, login, token refresh and password change.
- AuthenticateUserApi: admin user login and token refresh.
- CacheApi: clears cached entries for one store.
- CatalogApi: admin management of catalogs and their category entries.
- CategoryApi: public category browsing and admin create, update, move, delete.
- ConfigurationsApi: admin payment and shipping configuration endpoints; flows show no project calls.
- ContactApi: sends the storefront contact form by email.
- ContentAdministrationApi: admin file browser: list, upload, rename, remove and download content images.
- ContentApi: content pages, boxes and files, public reads and admin edits.
- CustomerApi: admin customer management and the logged-in customer's profile and address.
- CustomerNewsletterApi: newsletter sign-up, update and removal by email.
- CustomerReviewApi: reviews written about customers.
- DefaultController: returns application version and build time at `GET /`.
- FileUploadExceptionAdvice: handles upload errors such as size limits (inferred from the name).
- FilesController: serves static files and digital product downloads.
- ImagesController: serves product, logo and content images, with a placeholder when missing.
- MarketPlaceApi: marketplace view and new store signup with token verification.
- MerchantStoreApi: store create, update, delete, branding, child stores and languages.
- ModulesApi: lists integration modules (inferred; not in the entry-point table).
- OptinApi: admin creation of opt-in types.
- OrderApi: checkout, customer order history and admin order list, status and customer edits.
- OrderPaymentApi: payment start, transactions list, capturable orders, capture and refund.
- OrderShippingApi: shipping quotes for a cart.
- OrderStatusHistoryApi: read and add order status history entries.
- OrderTotalApi: computes cart totals with shipping and tax.
- PaymentApi: lists and configures payment modules for a store.
- ProductApi: v1 product create, update, delete, lookup and category links.
- ProductApiV2: v2 product create, read, update, delete and listing.
- ProductAttributeOptionApi: product options, option values and product attributes.
- ProductGroupApi: product groups such as featured items.
- ProductImageApi: upload, update, list and delete product images.
- ProductInventoryApi: stock records per product or SKU.
- ProductManufacturerApi: manufacturer lookup and admin management.
- ProductPriceApi: prices per product SKU and inventory record.
- ProductPropertySetApi: option sets grouping properties for product types.
- ProductRelationshipApi: related products for a product.
- ProductReviewApi: product reviews, read and admin create, update, delete.
- ProductTypeApi: product types management.
- ProductVariantApi: v2 product variants (sellable SKUs).
- ProductVariantGroupApi: v2 variant groups and their images.
- ProductVariationApi: v2 variations and variant price calculation.
- PublicConfigsApi: public store settings for the storefront.
- ReferencesApi: countries, zones, currencies, languages and measure units.
- ResetCustomerPasswordApi: customer password reset request, token check and new password.
- ResetUserPasswordApi: admin user password reset request, token check and new password.
- RestErrorHandler: maps exceptions to JSON error responses with HTTP status.
- SearchApi: product search and autocomplete.
- SearchToolsApi: admin trigger to rebuild the search index.
- SecurityApi: lists groups and permissions.
- ShippingConfigurationApi: shipping modules, origin address and package definitions.
- ShippingExpeditionApi: shipping expedition settings and ship-to countries.
- ShopErrorController: catch-all handler for `/error`.
- ShoppingCartApi: cart create, read, modify, promo codes and item removal.
- StoreContactRESTController: older store info and contact form endpoints under `/services/public`.
- SystemRESTController: older admin endpoints for modules and opt-ins under `/services/private`.
- TaxClassApi: tax classes management.
- TaxRatesApi: tax rates management.
- UserApi: admin users: create, update, enable, password and listing.

=== entities ===
- AbstractUserConnection: base for social login connections (inferred).
- AbstractUserConnectionWithCompositeKey: social login connection with composite key, table `USERCONNECTION`.
- AuditSection: embedded created and modified dates and user, shared by many entities.
- Billing: embedded billing address and contact of a customer or order.
- Catalog: a named set of categories for a store.
- CatalogCategoryEntry: one category placed in a catalog.
- Category: product category in a tree, scoped to a store.
- CategoryDescription: category name and texts per language.
- Content: CMS page or box of a store.
- ContentDescription: content texts per language.
- Country: reference country with ISO code.
- CountryDescription: country name per language.
- CredentialsReset: password reset token and expiry for a customer (inferred).
- CreditCard: embedded card details on an order (inferred).
- Currency: reference currency.
- Customer: shopper account with addresses, groups and reviews, per store.
- CustomerAttribute: value of a custom option for a customer.
- CustomerOptin: a customer's sign-up to an opt-in, such as the newsletter.
- CustomerOption: custom field definition for customers.
- CustomerOptionDescription: customer option name per language.
- CustomerOptionSet: links a customer option with its allowed values.
- CustomerOptionValue: allowed value of a customer option.
- CustomerOptionValueDescription: customer option value name per language.
- CustomerReview: review written about a customer.
- CustomerReviewDescription: customer review text per language.
- Delivery: embedded shipping address of a customer or order.
- DigitalProduct: downloadable file attached to a product.
- FileHistory: history of stored files (inferred from table `FILE_HISTORY`).
- GeoZone: geographic zone grouping (inferred).
- GeoZoneDescription: geo zone name per language.
- Group: security group of users or customers, table `SM_GROUP`.
- IntegrationModule: available payment or shipping module, table `MODULE_CONFIGURATION`.
- Language: supported language.
- Manufacturer: product brand or maker, per store.
- ManufacturerDescription: manufacturer name per language.
- MerchantConfiguration: store setting by key, including encrypted module configurations.
- MerchantLog: store-level log entries, such as integration errors (inferred).
- MerchantStore: one shop, with address, currency, languages and optional parent store.
- Optin: opt-in type a store offers, such as newsletter.
- Optionable: interface for entities with options (inferred).
- Order: placed order with status, totals, addresses and payment info.
- OrderAccount: subscription or recurring account for an order (inferred).
- OrderAccountProduct: product line within an order account (inferred).
- OrderAttribute: extra key-value data on an order.
- OrderProduct: one product line in an order.
- OrderProductAttribute: chosen option on an order line.
- OrderProductDownload: download right for a digital product in an order.
- OrderProductPrice: price applied to an order line.
- OrderStatusHistory: status change entry with comment on an order.
- OrderTotal: subtotal, tax, shipping or total line of an order.
- Permission: permission granted to groups.
- Product: sellable product with SKU, dimensions, categories, type and tax class.
- ProductAttribute: links a product to an option value, with price or display-only flag.
- ProductAvailability: stock quantity, order limits and prices of a product or variant.
- ProductDescription: product name, texts and URL per language.
- ProductDimensions: embedded length, width, height and weight (inferred).
- ProductImage: product image or video URL.
- ProductImageDescription: image texts per language.
- ProductOption: option type such as size or colour.
- ProductOptionDescription: option name per language.
- ProductOptionSet: group of options and values for a product type.
- ProductOptionValue: value of an option, such as red or large.
- ProductOptionValueDescription: option value name per language.
- ProductPrice: price of a product availability, with optional special price.
- ProductPriceDescription: price label and appender per language.
- ProductRelationship: link between products, also used for product groups.
- ProductReview: customer review of a product.
- ProductReviewDescription: product review text per language.
- ProductType: kind of product, used to group option sets.
- ProductTypeDescription: product type name per language.
- ProductVariant: sellable SKU of a product built from variations.
- ProductVariantGroup: group of variants sharing images.
- ProductVariantImage: image of a variant group.
- ProductVariantImageDescription: variant image texts per language.
- ProductVariation: option and value pair used to define variants.
- Quote: stored shipping quote, table `SHIPPING_QUOTE`.
- RemoteUser: user authenticated from an outside source (inferred).
- ShippingOrigin: store's ship-from address, table `SHIPING_ORIGIN`.
- ShoppingCart: cart identified by code, optionally owned by a customer.
- ShoppingCartAttributeItem: chosen option on a cart item.
- ShoppingCartItem: product line in a cart with quantity and price.
- SystemConfiguration: global system setting by key.
- SystemNotification: system-wide notification message (inferred).
- TaxClass: tax category assigned to products.
- TaxRate: tax rate for a country or zone and tax class.
- TaxRateDescription: tax rate label per language.
- Transaction: payment transaction on an order, table `SM_TRANSACTION`.
- User: admin user of one or more stores, table `USERS`.
- UserConnection: social login connection, table `UserConnection`.
- UserConnectionPK: composite key for a user connection.
- Zone: state or province within a country.
- ZoneDescription: zone name per language.
