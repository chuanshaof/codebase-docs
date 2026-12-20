=== overview.one_line ===
An open-source e-commerce backend: catalog, carts, checkout, orders, and store administration over REST.

=== overview.what_it_does ===
It stores products, prices, stock, categories, customers, carts, orders, payments, content pages and store settings. Shoppers browse, fill carts and check out through a public REST API. Store staff manage the catalog, orders, users and store configuration through private admin endpoints. It sends emails, stores files and images, and calls payment and shipping providers.

=== overview.users ===
- Shopper (storefront app): browses products, manages a cart, registers, logs in, checks out, views orders.
- Store administrator (admin app): manages products, categories, prices, stock, content, taxes and shipping.
- Order manager: lists orders, changes status, records history, views payment transactions.
- Super admin / marketplace owner: creates stores, child stores and admin users.
- Search and integrations: product indexing into a search engine, payment and shipping provider callbacks (inferred).

=== overview.called_by ===
Storefront web or mobile app, admin console, other systems over REST.

=== overview.system ===
One Spring Boot web app with a REST API, backed by one relational database.

=== overview.uses ===
- Database: MySQL in production, H2 for tests and local runs, through Spring Data JPA and Hibernate.
- Payments: Braintree, Stripe, PayPal, BeanStream, money order modules.
- Shipping: UPS, USPS, Canada Post starter, custom weight and distance rules, store pickup.
- Mail: JavaMail SMTP or AWS SES, Freemarker email templates.
- Files: Amazon S3, Google Cloud Storage, local disk or Infinispan for images and files.
- Search: OpenSearch through the shopizer search starter.
- Cache and rules: Ehcache and Infinispan caches; Drools rules engine.
- Geo: MaxMind GeoIP2 and Google Maps services.

=== overview.features ===
- Product catalog with options, variants and prices
- Categories, manufacturers and product groups
- Shopping cart with promo codes
- Checkout, payment and shipping quotes
- Order management and status history
- Customer accounts, reviews and newsletter opt-in
- Content pages, boxes and file uploads
- Multi-store setup with admin users and permissions

=== overview.modules ===
- sm-core-model: JPA entities such as products, orders, customers and stores.
- sm-core: services, repositories, payment and shipping modules, file storage, caching, email senders.
- sm-core-modules: shared module code and constants for integrations.
- sm-shop-model: API request and response objects (readable and persistable models).
- sm-shop: Spring Boot application, REST controllers, facades, mappers, populators and security.
- shopizer (parent): Maven parent on Spring Boot 2.5.12 and Java 11.

=== overview.start_files ===
- sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java: application entry point.
- sm-shop/src/main/resources/application.properties: ports, logging, actuator and upload settings.
- sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java: checkout and order logic hub.
- sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java: base service every entity service extends.

=== architecture.summary ===
A layered Maven build. REST controllers in `sm-shop` call facades. Facades convert API models with mappers or populators and call services in `sm-core`. Services extend `SalesManagerEntityServiceImpl` and use Spring Data repositories over JPA entities from `sm-core-model`. Integrations sit behind module interfaces such as `PaymentModule`, `ShippingQuoteModule` and `FileGet`.

=== architecture.layers ===
The app starts in `ShopApplication.main`. `sm-shop` holds the web layer: controllers such as `OrderApi`, `ProductApi` and `CustomerApi` under `/api/v1` and `/api/v2`. Public paths serve shoppers; `/private` paths serve admins; `/auth` paths need a logged-in customer.

Controllers stay thin. They resolve the store and language, then call a facade, for example `facade.OrderFacadeImpl`, `ProductCommonFacadeImpl` or `ContentFacadeImpl`. Facades check users with `UserFacadeImpl` or `AuthorizationUtils`, convert request objects to entities with mappers like `PersistableProductMapper` or populators like `PersistableOrderApiPopulator`, and call services.

`sm-core` holds the business layer. Services like `OrderServiceImpl`, `ShoppingCartServiceImpl`, `PaymentServiceImpl` and `ShippingServiceImpl` hold rules and totals. Most extend `SalesManagerEntityServiceImpl`, which wraps a `JpaRepository` with `save`, `update`, `delete` and `getById`. Repositories such as `CustomerRepository` and `ShoppingCartRepository` run JPQL queries.

Integrations are pluggable modules in `sm-core`. `PaymentModule` has implementations like `BraintreePayment` and `Stripe3Payment`. `ShippingQuoteModule` has `UPSShippingQuote` and `USPSShippingQuote`. File storage uses `S3StaticContentAssetsManagerImpl`, `GCPStaticContentAssetsManagerImpl` or local managers. Module settings are stored as encrypted JSON in `MERCHANT_CONFIGURATION`.

Responses go back through readable mappers or populators such as `ReadableShoppingCartMapper` and `ReadableOrderPopulator`. Errors are turned into JSON by `RestErrorHandler`.

=== architecture.cross_cutting ===
- Security: JWT tokens from `JWTTokenUtil`, Spring Security `AuthenticationManager`, and checks in `UserFacadeImpl.authorizedGroup`, `AuthorizationUtils.authorizeUser` and `@PreAuthorize` on `FilesController.downloadProduct`.
- Transactions: `@Transactional` on cart service methods such as `ShoppingCartServiceImpl.getByCode`; `SalesManagerEntityServiceImpl.save` calls `saveAndFlush`.
- Error handling: `RestErrorHandler` maps `ResourceNotFoundException` to 404, `UnauthorizedException` to 401, runtime and conversion errors to 400, others to 500.
- Caching: `CacheUtils` wraps a Spring `Cache`; `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`; `CacheApi.clearCache` evicts.
- Events: `ApplicationEventPublisher` used by `ProductImageServiceImpl` and `PublishProductAspect`; `IndexProductEventListener` reloads products for search indexing.
- Async: `facade.OrderFacadeImpl.notify`, `EmailTemplatesUtils.sendContactEmail` and `customer.CustomerFacadeImpl.resetPasswordRequest` run `@Async`.
- Encryption: `EncryptionImpl.encrypt` and `EncryptionImpl.decrypt` protect payment and shipping module settings.
- Validation: `FileNameUtils.validFileName` checks uploads; `CredentialsServiceImpl.validateCredentials` checks guest checkout passwords.

=== architecture.feature_map ===
- Catalog products: `ProductApi`, `ProductApiV2`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`.
- Product options and attributes: `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOptionServiceImpl`, `ProductAttribute`.
- Variants: `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`, `ProductVariation`.
- Inventory and prices: `ProductInventoryApi`, `ProductPriceApi`, `ProductInventoryFacadeImpl`, `ProductPriceFacadeImpl`, `ProductAvailability`, `ProductPrice`.
- Categories: `CategoryApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `Category`.
- Cart: `ShoppingCartApi`, `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`.
- Checkout and orders: `OrderApi`, `facade.OrderFacadeImpl`, `OrderServiceImpl`, `Order`.
- Payments: `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `PaymentModule`, `Transaction`.
- Shipping: `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingServiceImpl`, `ShippingQuoteModule`, `Quote`.
- Customers: `CustomerApi`, `AuthenticateCustomerApi`, `facade.CustomerFacadeImpl`, `CustomerServiceImpl`, `Customer`.
- Admin users and security: `UserApi`, `AuthenticateUserApi`, `SecurityApi`, `UserFacadeImpl`, `User`, `Group`.
- Stores: `MerchantStoreApi`, `MarketPlaceApi`, `StoreFacadeImpl`, `MerchantStoreServiceImpl`, `MerchantStore`.
- Content and files: `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`.
- Taxes: `TaxClassApi`, `TaxRatesApi`, `TaxClass`, `TaxRate`.
- Search: `SearchApi`, `SearchToolsApi`, `SearchServiceImpl`.

=== architecture.exceptions ===
- `MerchantStoreApi.validateUserPermission` checks store access by hand; its own TODO says Spring Security should be used.
- `OrderApi.updateOrderStatus` calls `OrderServiceImpl.getOrder` directly from the controller, skipping the facade.
- `ProductImageApi.uploadImage` and `ProductImageApi.deleteImage` call services directly instead of a facade.
- Two customer facades coexist: `facade.CustomerFacadeImpl` and `customer.CustomerFacadeImpl`; same for order and cart facades.
- Conversion mixes old populators (`ReadableProductPopulator`, `PersistableOrderApiPopulator`) with newer mappers (`ReadableProductMapper`, `ReadableCategoryMapper`).
- `SystemRESTController` and `StoreContactRESTController` use an older `/services` path style.
- `DefaultController.version` builds JSON by string concatenation instead of returning an object.

=== flows ===
Flow: Checkout of a logged-in customer's cart
Trigger: `POST /api/v1/auth/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `CustomerServiceImpl.getByNick` loads the customer from the token's user name.
2. `ShoppingCartServiceImpl.getByCode` loads the cart from `SHOPPING_CART`.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` adds shipping; `OrderServiceImpl.caculateOrderTotal` computes totals.
5. `PersistablePaymentPopulator.populate` builds the payment; `OrderServiceImpl.processOrder` saves the order and payment (inferred: payment runs inside).
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `facade.OrderFacadeImpl.notify` sends emails asynchronously.
7. `order.OrderFacadeImpl.orderConfirmation` builds the response.
Reads: `CUSTOMER`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`, `CURRENCY`, `COUNTRY`, `ZONE`.
Writes: `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `ORDER_ATTRIBUTE`, `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `CUSTOMER`.
Outside calls: payment provider through `PaymentModule` (inferred), email.
On failure: exceptions reach `RestErrorHandler`; the depth limit hides whether a failed payment rolls back the order.

Flow: Guest checkout
Trigger: `POST /api/v1/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the supplied password.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds the customer and saves it with `CustomerServiceImpl.saveOrUpdate`.
4. `facade.CustomerFacadeImpl.checkIfUserExists` checks the user name per store.
5. `facade.OrderFacadeImpl.processOrder` runs the same order path as the logged-in checkout.
6. `order.OrderFacadeImpl.orderConfirmation` returns the confirmation.
Reads: same tables as the logged-in checkout.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `SM_TRANSACTION`, `SHOPPING_CART`.
Outside calls: payment provider (inferred), email.
On failure: a guest customer row may already be saved when the order fails (inferred; depends on transaction boundaries the digest does not show).

Flow: Payment initialisation
Trigger: `POST /api/v1/auth/cart/{code}/payment/init` -> `OrderPaymentApi.init`
Steps:
1. `CustomerServiceImpl.getByNick` and `ShoppingCartServiceImpl.getByCode` load customer and cart.
2. `PersistablePaymentPopulator.populate` builds the payment request.
3. `PaymentServiceImpl.initTransaction` finds configured modules with `PaymentServiceImpl.getPaymentModulesConfigured` and `PaymentServiceImpl.getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the selected provider, such as `BraintreePayment` or `Stripe3Payment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` builds the response.
Reads: `CUSTOMER`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Writes: `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: the payment provider's API.
On failure: provider errors surface through `RestErrorHandler`; no retry is visible.

Flow: Add or change cart items
Trigger: `POST /api/v1/cart` -> `ShoppingCartApi.addToCart`; `PUT /api/v1/cart/{code}` -> `ShoppingCartApi.modifyCart`
Steps:
1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `facade.ShoppingCartFacadeImpl.uniqueShoppingCartCode`.
2. For changes, `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `facade.ShoppingCartFacadeImpl.getCartModel`.
3. Promo codes go through `POST /api/v1/cart/{code}/promo/{promo}`, saved by `SalesManagerEntityServiceImpl.save`.
4. `ShoppingCartServiceImpl.deleteShoppingCartItem` removes items on `ShoppingCartApi.deleteCartItem`.
5. `ReadableShoppingCartMapper.convert` returns the cart.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: none shown.
On failure: unknown products or carts end in `RestErrorHandler` responses.

Flow: Shipping quote for a cart
Trigger: `POST /api/v1/cart/{code}/shipping` -> `OrderShippingApi.shipping`
Steps:
1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` resolves the delivery country.
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured `ShippingQuoteModule`.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` build the answer.
Reads: `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`.
Outside calls: carrier APIs such as `UPSShippingQuote` or `USPSShippingQuote`.
On failure: carrier errors are likely logged to `MERCHANT_LOG` (inferred from the write).

Flow: Create or update a product (admin)
Trigger: `POST /api/v1/private/product` -> `ProductApi.create`; `POST /api/v2/private/product` -> `ProductApiV2.createV2`
Steps:
1. `ProductCommonFacadeImpl.saveProduct` loads any existing product by id.
2. `PersistableProductMapper.merge` copies request data onto the entity.
3. `ProductServiceImpl.saveProduct` saves product, descriptions, availability, prices and images.
4. `PublishProductAspect` publishes a product event (inferred); `IndexProductEventListener` reloads it for search.
Reads: `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
Writes: `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_VARIANT`, `PRODUCT_RELATIONSHIP`.
Outside calls: search index through `SearchModule` (inferred).
On failure: `ConversionRuntimeException` gives 400; other errors give 500 through `RestErrorHandler`.

Flow: Customer registration and login
Trigger: `POST /api/v1/customer/register` -> `AuthenticateCustomerApi.register`; `POST /api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`
Steps:
1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects a duplicate user name in the store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the customer with `facade.CustomerFacadeImpl.getCustomerModel`.
3. `CustomerServiceImpl.saveOrUpdate` saves it; `PasswordEncoder.encode` hashes the password (inferred, via `CustomerPopulator`).
4. `AuthenticationManager.authenticate` logs the customer in.
5. `UserDetailsService.loadUserByUsername` loads details; `JWTTokenUtil.generateToken` returns a JWT.
Reads: `COUNTRY`, `ZONE`, `LANGUAGE`, `CUSTOMER_OPTION`, `SM_GROUP`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: none beyond Spring Security.
On failure: bad credentials fail in `AuthenticationManager.authenticate`; handling is outside the digest.

Flow: Configure a payment module (admin)
Trigger: `POST /api/v1/private/modules/payment` -> `PaymentApi.configure`
Steps:
1. `PaymentServiceImpl.getPaymentMethods` lists modules through `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.savePaymentModuleConfiguration` validates with `PaymentModule.validateModuleConfiguration`.
3. `MerchantConfigurationServiceImpl.getMerchantConfiguration` loads current settings; `EncryptionImpl.decrypt` decrypts them.
4. `ConfigurationModulesLoader.loadIntegrationConfigurations` parses JSON; `ConfigurationModulesLoader.toJSONString` writes it back.
5. `EncryptionImpl.encrypt` and `MerchantConfigurationServiceImpl.saveOrUpdate` store the result.
Reads: `MODULE_CONFIGURATION`.
Writes: `MERCHANT_CONFIGURATION`.
Outside calls: none.
On failure: parse errors become `ServiceException` from `ConfigurationModulesLoader.loadIntegrationConfigurations`.

Flow: Change an order's status (admin)
Trigger: `PUT /api/v1/private/orders/{id}/status` -> `OrderApi.updateOrderStatus`
Steps:
1. `AuthorizationUtils.authenticatedUser` and `AuthorizationUtils.authorizeUser` check role and store access.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` entry.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.
Reads: `MERCHANT_STORE`, `USERS`.
Writes: `ORDERS`, `ORDER_STATUS_HISTORY`, `ORDER_TOTAL`, `ORDER_PRODUCT`.
Outside calls: customer email may follow (inferred from `EmailTemplatesUtils.sendUpdateOrderStatusEmail`).
On failure: a `ServiceException` is printed with `printStackTrace` and swallowed, so the caller may see success.

=== risks ===
Risk: Capture, refund and authorize endpoints do nothing visible
Where: `OrderPaymentApi.capturePayment`, `OrderPaymentApi.refundPayment`, `OrderPaymentApi.authorizePayment`
Why: The digest shows no project calls; admins may believe money moved when it did not.

Risk: Error handler can crash on exceptions without a cause
Where: `RestErrorHandler.handleServiceException`
Why: The generic handler calls `Objects.requireNonNull(exception.getCause())`; the runtime handler dereferences the cause too, hiding the real error.

Risk: Order status failures are swallowed
Where: `facade.OrderFacadeImpl.updateOrderStatus`
Why: It calls `ServiceException.printStackTrace` instead of failing, so status history may silently not be saved.

Risk: Deleting a category deletes products
Where: `CategoryApi.delete`
Why: `<data_access>` shows writes to `PRODUCT`, `PRODUCT_PRICE`, `PRODUCT_AVAILABILITY` and more; one admin call can remove catalog data.

Risk: GET requests write data
Where: `ShoppingCartApi.getByCode`, `OrderShippingApi.shipping`, `OrderTotalApi.calculateTotal`
Why: Reads also write `SHOPPING_CART` and `SHIPPING_QUOTE`; caches, retries and crawlers can change state.

Risk: Authorization is inconsistent across admin endpoints
Where: `AuthorizationUtils.authorizeUser`, `MerchantStoreApi.validateUserPermission`
Why: Orders and categories check store access in code; product, content and customer flows show no such check (inferred, security config not analysed).

Risk: Two handlers on the same route
Where: `ProductApi.changeProductOrder`, `ProductApi.update`
Why: Both map `PATCH /api/v1/private/product/{id}`; Spring may fail at startup or pick one unexpectedly (inferred).

Risk: Integration options parsed under the wrong key
Where: `ConfigurationModulesLoader.loadIntegrationConfigurations`
Why: It checks `integrationKeys` before reading `integrationOptions`, so options may be lost or null for payment and shipping modules.

Risk: Product display can throw on missing stock quantity
Where: `ReadableProductPopulator.populate`
Why: It calls `getProductQuantity().intValue()` after a null check that only guards the setter, so null quantities break product pages.

Risk: Image errors return a placeholder silently
Where: `ImagesController.printImage`
Why: Storage failures are logged and a placeholder image is served, so broken storage can go unnoticed.

=== risks.questions ===
- Are capture, refund and authorize in `OrderPaymentApi` intentionally unfinished, and how are payments captured today?
- Which file storage backend runs in production: S3, GCP, local or Infinispan?
- Which payment and shipping modules are live, and where are their credentials managed?
- Is the v1 or v2 product API the one clients use, and can the other be retired?
- Where are `/private` and `/auth` paths secured, and which roles map to which endpoints?
- Is OpenSearch indexing required in production, and how is the index rebuilt?
- Why does `CategoryApi.delete` cascade into product tables, and is that intended?
- Are `ConfigurationsApi` and `CustomerNewsletterApi.update` meant to be implemented or removed?

=== controllers ===
- AbstractController: Shared base for older web controllers.
- AuthenticateCustomerApi: Customer register, login, token refresh and password change.
- AuthenticateUserApi: Admin user login and JWT refresh.
- CacheApi: Clears a store's cache entries.
- CatalogApi: Admin management of catalogs and their category entries.
- CategoryApi: Public category browsing and admin category create, update, move, delete.
- ConfigurationsApi: Payment and shipping configuration endpoints; no project calls visible.
- ContactApi: Sends the storefront contact form by email.
- ContentAdministrationApi: Admin file and image library: list, upload, rename, remove, download.
- ContentApi: Content pages, boxes and file uploads, public read and admin write.
- CustomerApi: Customer profile, addresses, admin customer management.
- CustomerNewsletterApi: Newsletter opt-in for customers.
- CustomerReviewApi: Reviews written about customers.
- DefaultController: Returns application version and build timestamp.
- FileUploadExceptionAdvice: Handles upload size errors (inferred from name).
- FilesController: Serves static store files and protected digital product downloads.
- ImagesController: Serves product, logo and content images from storage.
- MarketPlaceApi: Marketplace view, store signup and signup verification.
- MerchantStoreApi: Admin store create, update, delete, branding and child stores.
- ModulesApi: Lists integration modules (inferred from name).
- OptinApi: Admin creation of opt-in campaigns.
- OrderApi: Checkout, customer order history and admin order management.
- OrderPaymentApi: Payment init, transactions, capture, refund and capturable orders.
- OrderShippingApi: Shipping quotes for a cart.
- OrderStatusHistoryApi: Reads and adds order status history.
- OrderTotalApi: Calculates cart and order totals.
- PaymentApi: Admin list and configuration of payment modules.
- ProductApi: Version 1 product CRUD, lookup and category links.
- ProductApiV2: Version 2 product CRUD, lookup and listing.
- ProductAttributeOptionApi: Product options, option values and product attributes.
- ProductGroupApi: Product groups such as featured items.
- ProductImageApi: Product image upload, details and delete.
- ProductInventoryApi: Product stock records per SKU or product.
- ProductManufacturerApi: Manufacturer browsing and admin management.
- ProductPriceApi: Product prices per inventory record.
- ProductPropertySetApi: Admin sets of options tied to product types.
- ProductRelationshipApi: Related products for a product.
- ProductReviewApi: Product reviews read and admin write.
- ProductTypeApi: Admin product types.
- ProductVariantApi: Product variants per product.
- ProductVariantGroupApi: Variant groups and their images.
- ProductVariationApi: Variations combining options and values; variant price calculation.
- PublicConfigsApi: Public store configuration for the storefront.
- ReferencesApi: Countries, zones, languages, currencies and measures.
- ResetCustomerPasswordApi: Customer password reset request, verify and change.
- ResetUserPasswordApi: Admin user password reset request, verify and change.
- RestErrorHandler: Turns exceptions into JSON error responses with HTTP status.
- SearchApi: Product search and autocomplete.
- SearchToolsApi: Triggers search reindexing.
- SecurityApi: Lists groups and permissions.
- ShippingConfigurationApi: Shipping modules, origin and packages configuration.
- ShippingExpeditionApi: Shipping expedition settings and ship-to countries.
- ShopErrorController: Catch-all error page for `/error`.
- ShoppingCartApi: Cart create, read, modify, promo and item removal.
- StoreContactRESTController: Older public store info and contact endpoints.
- SystemRESTController: Older admin endpoints for modules and opt-ins.
- TaxClassApi: Admin tax classes.
- TaxRatesApi: Admin tax rates.
- UserApi: Admin user management, profile, password and enable flag.

=== entities ===
- AbstractUserConnection: Base mapping for social login connections.
- AbstractUserConnectionWithCompositeKey: Social connection base with composite key.
- AuditSection: Embedded created and modified dates and user.
- Billing: Embedded billing address of a customer or order.
- Catalog: Named catalog grouping categories for a store.
- CatalogCategoryEntry: Link of a category into a catalog.
- Category: Product category in a tree per store.
- CategoryDescription: Category name and text per language.
- Content: Content page, box or file record.
- ContentDescription: Content text and SEO fields per language.
- Country: Country reference data.
- CountryDescription: Country name per language.
- CredentialsReset: Embedded password reset token and expiry.
- CreditCard: Embedded card details on an order.
- Currency: Currency reference data.
- Customer: Shopper account with addresses, groups and reviews.
- CustomerAttribute: Value of a custom customer option.
- CustomerOptin: Customer subscription to an opt-in.
- CustomerOption: Custom field definition for customers.
- CustomerOptionDescription: Customer option name per language.
- CustomerOptionSet: Links customer options to values.
- CustomerOptionValue: Allowed value for a customer option.
- CustomerOptionValueDescription: Customer option value name per language.
- CustomerReview: Review about a customer.
- CustomerReviewDescription: Customer review text per language.
- Delivery: Embedded delivery address.
- DigitalProduct: Downloadable file attached to a product.
- FileHistory: History of stored files.
- GeoZone: Geographic zone grouping.
- GeoZoneDescription: Geo zone name per language.
- Group: Security group with permissions.
- IntegrationModule: Available payment or shipping module definition.
- Language: Supported language.
- Manufacturer: Product brand or maker.
- ManufacturerDescription: Manufacturer name per language.
- MerchantConfiguration: Store setting value, including encrypted module configuration.
- MerchantLog: Store-level log entry, for example module errors.
- MerchantStore: A store with address, languages, currency and parent store.
- Optin: Opt-in campaign such as a newsletter.
- Optionable: Shared shape for option-based entities.
- Order: Placed order with totals, addresses, status and products.
- OrderAccount: Recurring billing account for an order.
- OrderAccountProduct: Product line in an order account.
- OrderAttribute: Extra key-value data on an order.
- OrderProduct: Product line in an order.
- OrderProductAttribute: Chosen option on an order line.
- OrderProductDownload: Download right for a digital order line.
- OrderProductPrice: Price detail of an order line.
- OrderStatusHistory: Status change entry for an order.
- OrderTotal: Subtotal, tax, shipping or total line of an order.
- Permission: Named permission granted to groups.
- Product: Sellable item with descriptions, images, stock, options and variants.
- ProductAttribute: Option value attached to a product, with price adjustment.
- ProductAvailability: Stock and quantity limits for a product or variant.
- ProductDescription: Product name and text per language.
- ProductDimensions: Embedded size and weight.
- ProductImage: Product image or video link.
- ProductImageDescription: Image alt text per language.
- ProductOption: Option such as size or color.
- ProductOptionDescription: Option name per language.
- ProductOptionSet: Set of options and values for a product type.
- ProductOptionValue: Value of an option such as red or large.
- ProductOptionValueDescription: Option value name per language.
- ProductPrice: Price of an availability record, with specials.
- ProductPriceDescription: Price label per language.
- ProductRelationship: Link between products or a product group.
- ProductReview: Customer review of a product.
- ProductReviewDescription: Product review text per language.
- ProductType: Product classification.
- ProductTypeDescription: Product type name per language.
- ProductVariant: Sellable variant of a product with its own SKU.
- ProductVariantGroup: Group of variants sharing images.
- ProductVariantImage: Image of a variant group.
- ProductVariantImageDescription: Variant image text per language.
- ProductVariation: Option and value pair defining a variant.
- Quote: Stored shipping quote for a cart or order.
- RemoteUser: User authenticated from an external source (inferred from name).
- ShippingOrigin: Store's ship-from address.
- ShoppingCart: Shopper cart identified by a code.
- ShoppingCartAttributeItem: Chosen option on a cart item.
- ShoppingCartItem: Product line in a cart.
- SystemConfiguration: Global system setting.
- SystemNotification: Global system notification.
- TaxClass: Tax category assigned to products.
- TaxRate: Tax percentage per country, zone and class.
- TaxRateDescription: Tax rate name per language.
- Transaction: Payment transaction on an order.
- User: Admin user with groups and store.
- UserConnection: Social login connection row.
- UserConnectionPK: Composite key for a social connection.
- Zone: State or province reference data.
- ZoneDescription: Zone name per language.
