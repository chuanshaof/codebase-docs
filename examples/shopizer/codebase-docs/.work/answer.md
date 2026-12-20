=== overview.one_line ===
An open-source e-commerce backend: a multi-store online shop exposed as a REST API.

=== overview.what_it_does ===
It stores stores, products, prices, inventory, categories, customers, carts, orders, payments, content pages and tax rules. Shoppers browse, fill carts, get shipping quotes and check out through the API. Store staff manage the catalog, orders, shipping, payment and tax setup through private API calls. It also serves product images and files, and sends emails.

=== overview.users ===
- Shoppers (through a storefront app): browse the catalog, manage a cart, register, check out and view their orders.
- Store administrators (through an admin app): manage products, categories, content, customers, orders, shipping, payment and tax.
- Superadmins and marketplace operators: manage several stores, child stores and admin users; sign up new stores.
- Browsers and email clients: load product images, store logos and downloadable files by URL.

=== overview.called_by ===
Storefront and admin web apps over REST with JWT (inferred); browsers fetching images.

=== overview.system ===
One Spring Boot web app with a REST API, built from five Maven modules.

=== overview.uses ===
- Database: MySQL through JPA and Hibernate; H2 is also a dependency.
- Payments: Stripe, Braintree, PayPal, BeanStream and money order modules.
- Shipping: UPS, USPS, Canada Post, weight or price rules, store pickup.
- Mail: SMTP through JavaMail or Amazon SES, with Freemarker templates.
- Files: local disk, Infinispan, Amazon S3 or Google Cloud Storage.
- Search: OpenSearch through the shopizer search starter.
- Cache: Ehcache and Infinispan through Spring Cache.
- Other: Drools rules, MaxMind GeoIP2, Google Maps services.

=== overview.features ===
- Multi-store and marketplace setup
- Product catalog with options, variants and prices
- Inventory per product or variant
- Shopping cart and promo codes
- Checkout with shipping quotes, tax and payment
- Order management and status history
- Customer and admin accounts with JWT login
- Content pages, boxes and image files

=== overview.terms ===
- Merchant store: one shop (tenant); almost every call and table is scoped to a store code.
- Facade: the layer between REST controllers and core services; builds API objects from entities.
- Readable / Persistable: API objects for output (Readable) and for input (Persistable).
- Populator / Mapper: classes that copy data between entities and Readable or Persistable objects.
- Product availability: the inventory record for a product or variant, holding quantity and prices.
- Option, option value, attribute: a choosable feature (size), its values (large), and their link to a product.
- Integration module: a pluggable payment or shipping provider, configured per store.
- Optin: a consent record, such as a newsletter subscription.

=== overview.modules ===
- sm-core-model: JPA entities such as products, orders, customers and stores.
- sm-core: business services, repositories, payment and shipping modules, file storage, search and email.
- sm-core-modules: shared module interfaces and constants used by integrations.
- sm-shop-model: API request and response objects (Readable and Persistable classes).
- sm-shop: the Spring Boot app: REST controllers, facades, mappers, populators, security and config.

=== overview.start_files ===
- sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java: the app entry point.
- sm-shop/src/main/resources/application.properties: ports, logging, schema and actuator settings.
- sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java: the checkout and order logic.
- sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java: the base service every entity service extends.

=== architecture.summary ===
The code is layered across five Maven modules. A request reaches a REST controller in `sm-shop`, which calls a facade. The facade calls core services in `sm-core`, which use Spring Data repositories over JPA entities from `sm-core-model`. Mappers and populators turn entities into API objects from `sm-shop-model`. Payment, shipping, storage and search are pluggable modules.

=== architecture.layers ===
`sm-shop` holds the Spring Boot app, started by `ShopApplication.main`. REST controllers live under `com.salesmanager.shop.store.api.v1` and `v2`, for example `OrderApi`, `ProductApi` and `ProductApiV2`. Paths under `/api/v1/private` are for store staff. Paths under `/api/v1/auth` are for logged-in customers. Other `/api/v1` paths are public.

Controllers call facades, such as `CategoryFacadeImpl`, `ContentFacadeImpl` and `ProductCommonFacadeImpl`. Facades check input, load entities through services and convert results. Conversion uses mappers like `ReadableCategoryMapper` or older populators like `ReadableProductPopulator`.

`sm-core` holds the services, such as `OrderServiceImpl`, `PaymentServiceImpl`, `ShippingServiceImpl` and `ShoppingCartServiceImpl`. Most extend `SalesManagerEntityServiceImpl`, which wraps a `JpaRepository` with save, delete and lookup methods. Repositories such as `CustomerRepository` and `ShoppingCartRepository` run JPQL queries.

`sm-core` also holds pluggable modules. `PaymentModule` has implementations like `Stripe3Payment` and `BraintreePayment`. `ShippingQuoteModule` has `UPSShippingQuote`, `USPSShippingQuote` and rule-based ones. `FileGet` reads files from local disk, Infinispan, S3 or GCP. Per-store module settings are stored encrypted in `MERCHANT_CONFIGURATION`.

`sm-core-model` holds the JPA entities, such as `Product`, `Order`, `Customer` and `MerchantStore`. Text in several languages sits in separate description entities, such as `ProductDescription`.

A typical write: `OrderApi.checkout` calls `OrderFacadeImpl.processOrder`, which calls `OrderServiceImpl.processOrder`, which saves through repositories. Errors bubble up to `RestErrorHandler`, which turns them into JSON error bodies.

=== architecture.cross_cutting ===
- Security: `JWTTokenUtil` issues and refreshes tokens; `JWTAdminAuthenticationProvider` and `JWTCustomerAuthenticationProvider` authenticate admins and customers separately; `PasswordEncoder` hashes passwords.
- Authorization: controllers call `AuthorizationUtils.authorizeUser` or `UserFacadeImpl.authorizedGroup` by hand; `FilesController.downloadProduct` uses `@PreAuthorize`. Superadmins skip the store check.
- Transactions: `ShoppingCartServiceImpl` methods are `@Transactional`; `SalesManagerEntityServiceImpl.save` calls `saveAndFlush`. Other transaction boundaries are not visible in the digest.
- Error handling: `RestErrorHandler` maps `ResourceNotFoundException` to 404, `UnauthorizedException` to 401, `ServiceRuntimeException` to 400 and other exceptions to 500. `ShopErrorController` handles `/error`.
- Caching: `CacheUtils` wraps Spring `Cache`; `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode` are `@Cacheable`; `CacheApi.clearCache` evicts a store's entries.
- Events and async: `PublishProductAspect` and `ProductImageServiceImpl` publish product events; `IndexProductEventListener` reloads the product for search indexing. Emails go out through `@Async` methods like `EmailTemplatesUtils.sendContactEmail`.
- Secrets: `EncryptionImpl` encrypts payment and shipping module keys before they are saved in `MERCHANT_CONFIGURATION`.
- Localisation: `LabelUtils.getMessage` reads message bundles; entity text is stored per `Language` in description tables.

=== architecture.feature_map ===
- Stores and marketplace: `MerchantStoreApi`, `MarketPlaceApi`, `StoreFacadeImpl`, `MerchantStoreServiceImpl`, `MerchantStore`.
- Catalog products (v1): `ProductApi`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`.
- Products v2 and variants: `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`.
- Options and attributes: `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOptionServiceImpl`, `ProductAttribute`.
- Inventory and prices: `ProductInventoryApi`, `ProductPriceApi`, `ProductInventoryFacadeImpl`, `ProductPriceFacadeImpl`, `ProductAvailability`, `ProductPrice`.
- Categories and catalogs: `CategoryApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `CatalogApi`, `CatalogFacadeImpl`, `Category`.
- Cart: `ShoppingCartApi`, `ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`.
- Checkout and orders: `OrderApi`, `OrderFacadeImpl`, `OrderServiceImpl`, `Order`.
- Payments: `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `PaymentModule`, `Transaction`.
- Shipping: `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingExpeditionApi`, `ShippingServiceImpl`, `ShippingQuoteModule`.
- Customers and auth: `CustomerApi`, `AuthenticateCustomerApi`, `CustomerFacadeImpl`, `CustomerServiceImpl`, `Customer`.
- Admin users and security: `UserApi`, `AuthenticateUserApi`, `SecurityApi`, `UserFacadeImpl`, `User`, `Group`.
- Content and files: `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`.
- Tax: `TaxClassApi`, `TaxRatesApi`, `TaxClass`, `TaxRate`.
- Search: `SearchApi`, `SearchToolsApi`, `SearchServiceImpl`.

=== architecture.exceptions ===
- Two facade sets share class names: `OrderFacadeImpl`, `CustomerFacadeImpl` and `ShoppingCartFacadeImpl` each exist in an older `facade` package and a newer `v1` package.
- Mappers and populators do the same job side by side, for example `ReadableProductMapper` and `ReadableProductPopulator`.
- Some controllers skip the facade and call services directly, such as `OrderApi.checkout`, `PaymentApi.configure` and `ProductImageApi.uploadImage`.
- Authorization checks differ per controller: `AuthorizationUtils`, `UserFacadeImpl.authorizedGroup`, or the private `MerchantStoreApi.validateUserPermission`.
- `ContentApi.addFolder` is mapped to `DELETE /api/v1/content/folder`, returns 201 and has an empty body.
- `SearchToolsApi.contact` actually triggers search indexing; the method name looks copied.
- Older controllers under `/services`, `SystemRESTController` and `StoreContactRESTController`, sit beside the `/api/v1` controllers.
- Version 1 and version 2 product APIs coexist; `ProductCommonFacadeImpl` notes that version 2 recommends product variants.

=== flows ===
Flow: Checkout by a logged-in customer
Trigger: `POST /api/v1/auth/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `CustomerServiceImpl.getByNick` loads the customer from the token's user name.
2. `ShoppingCartServiceImpl.getByCode` loads and refreshes the cart.
3. `OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. It gets shipping with `ShippingQuoteServiceImpl.getShippingSummary` and totals with `OrderServiceImpl.caculateOrderTotal`.
5. `PersistablePaymentPopulator.populate` builds the payment; `OrderServiceImpl.processOrder` saves the order and takes payment (inferred).
6. `ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `OrderFacadeImpl.notify` sends the confirmation asynchronously.
7. `OrderFacadeImpl.orderConfirmation` builds the response.
Reads: `COUNTRY`, `CURRENCY`, `LANGUAGE`, `MERCHANT_CONFIGURATION`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `ZONE`.
Writes: `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `CUSTOMER`, `SHOPPING_CART` and their child tables.
Outside calls: the store's payment module (inferred); email through the async notify.
On failure: exceptions reach `RestErrorHandler`. Whether a failed save undoes a payment is not visible: the tree stops at the depth limit.

Flow: Checkout by a guest
Trigger: `POST /api/v1/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the supplied credentials.
3. `CustomerFacadeImpl.populateCustomerModel` builds the customer and saves it with `CustomerServiceImpl.saveOrUpdate`.
4. The customer is marked not anonymous; `CustomerFacadeImpl.checkIfUserExists` checks for an existing account.
5. `OrderFacadeImpl.processOrder` runs as in the logged-in checkout.
6. `OrderFacadeImpl.orderConfirmation` builds the response, using `LocaleUtils.getLocale`.
Reads: same as the logged-in checkout.
Writes: same as the logged-in checkout, including a new `CUSTOMER` row.
Outside calls: payment module (inferred); email.
On failure: errors go to `RestErrorHandler`. A customer row may stay behind if the order fails later (inferred).

Flow: Payment start
Trigger: `POST /api/v1/cart/{code}/payment/init` -> `OrderPaymentApi.init`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `PersistablePaymentPopulator.populate` builds the payment object.
3. `PaymentServiceImpl.initTransaction` finds the configured module with `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` formats it with `PricingServiceImpl.getDisplayAmount`.
Reads: `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Writes: `SM_TRANSACTION`, `SHOPPING_CART` and its item tables.
Outside calls: the payment provider's API.
On failure: provider errors surface as exceptions to `RestErrorHandler`.

Flow: Shipping quote for a cart
Trigger: `POST /api/v1/cart/{code}/shipping` -> `OrderShippingApi.shipping`
Steps:
1. `ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` resolves the delivery country from cache or database.
3. `OrderFacadeImpl.getShippingQuote` builds shipping items with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules for prices.
5. `OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the result.
6. `LabelUtils.getMessage` adds translated labels.
Reads: `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART` and its item tables.
Outside calls: carriers such as UPS or USPS through `ShippingQuoteModule` (inferred).
On failure: errors go to `RestErrorHandler`; module errors may be logged to `MERCHANT_LOG` (inferred).

Flow: Add to cart
Trigger: `POST /api/v1/cart` -> `ShoppingCartApi.addToCart`
Steps:
1. `ShoppingCartFacadeImpl.addToCart` creates a new cart.
2. `ShoppingCartFacadeImpl.uniqueShoppingCartCode` generates the cart code.
3. The item is added and saved (inferred; the tree stops here).
4. `ShoppingCartFacadeImpl.readableShoppingCart` builds the response.
Later changes use `PUT /api/v1/cart/{code}` -> `ShoppingCartFacadeImpl.modifyCart`, and promo codes use `POST /api/v1/cart/{code}/promo/{promo}`.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: none.
On failure: errors go to `RestErrorHandler`.

Flow: Create a product (admin)
Trigger: `POST /api/v1/private/product` -> `ProductApi.create`
Steps:
1. `ProductCommonFacadeImpl.saveProduct` loads any existing product with `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` copies the request into the entity.
3. `ProductServiceImpl.saveProduct` saves the product and its children.
4. Product events go to `IndexProductEventListener` for search indexing (inferred from `PublishProductAspect`).
The v2 path is `POST /api/v2/private/product` -> `ProductApiV2.createV2`, which also writes option values.
Reads: `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
Writes: `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT` and description tables.
Outside calls: search index (inferred).
On failure: errors go to `RestErrorHandler`.

Flow: Customer registration and login
Trigger: `POST /api/v1/customer/register` -> `AuthenticateCustomerApi.register`
Steps:
1. `CustomerFacadeImpl.checkIfUserExists` rejects a duplicate user name in the store.
2. `CustomerFacadeImpl.registerCustomer` builds the customer with `getCustomerModel`.
3. `CustomerServiceImpl.saveOrUpdate` saves it.
4. `AuthenticationManager.authenticate` logs the new customer in.
5. `UserDetailsService.loadUserByUsername` loads the account.
6. `JWTTokenUtil.generateToken` returns a JWT.
Login alone is `POST /api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`, steps 4 to 6.
Reads: `COUNTRY`, `CUSTOMER_OPTION`, `LANGUAGE`, `SM_GROUP`, `ZONE`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: none.
On failure: bad credentials fail in `AuthenticationManager.authenticate`.

Flow: Change order status (admin)
Trigger: `PUT /api/v1/private/orders/{id}/status` -> `OrderApi.updateOrderStatus`
Steps:
1. `AuthorizationUtils.authenticatedUser` gets the admin or throws `UnauthorizedException`.
2. `AuthorizationUtils.authorizeUser` checks the role and the store.
3. `OrderServiceImpl.getOrder` loads the order.
4. `OrderFacadeImpl.updateOrderStatus` builds a history entry with a translated comment.
5. `OrderServiceImpl.addOrderStatusHistory` saves the status and history.
Reads: `MERCHANT_STORE`, `USERS`.
Writes: `ORDERS`, `ORDER_STATUS_HISTORY` and other order tables.
Outside calls: none shown.
On failure: a `ServiceException` is printed with `printStackTrace` and not rethrown.

Flow: Configure a payment module (admin)
Trigger: `POST /api/v1/private/modules/payment` -> `PaymentApi.configure`
Steps:
1. `PaymentServiceImpl.getPaymentMethods` lists modules with `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads the store's current setup.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` validates keys with `PaymentModule.validateModuleConfiguration`.
4. It decrypts the stored JSON with `EncryptionImpl.decrypt` and parses it with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. It writes JSON with `ConfigurationModulesLoader.toJSONString`, encrypts with `EncryptionImpl.encrypt`, and saves via `MerchantConfigurationServiceImpl.saveOrUpdate`.
Shipping modules follow the same path through `ShippingConfigurationApi.configure`.
Reads: `MODULE_CONFIGURATION`.
Writes: `MERCHANT_CONFIGURATION`.
Outside calls: none.
On failure: invalid keys fail validation and reach `RestErrorHandler`.

=== risks ===
Risk: Error handler can crash on its own
Where: `RestErrorHandler.handleServiceException`
Why: The catch-all calls `Objects.requireNonNull(exception.getCause())`. Exceptions without a cause make the handler throw, so clients lose the real error.

Risk: Payment capture, authorize and refund may do nothing
Where: `OrderPaymentApi.capturePayment`, `OrderPaymentApi.authorizePayment`, `OrderPaymentApi.refundPayment`
Why: The analysis finds no project calls from these endpoints. Staff may believe money moved when it did not. Check the code first.

Risk: Deleting a category can delete products
Where: `CategoryApi.delete` -> `CategoryFacadeImpl.deleteCategory`
Why: The data analysis lists writes to `PRODUCT`, `PRODUCT_PRICE`, `PRODUCT_REVIEW` and more. One admin click may remove catalog data.

Risk: Read requests change data
Where: `ShoppingCartServiceImpl.getByCode`, `OrderShippingApi.shipping`, `OrderTotalApi.calculateTotal`
Why: GET calls write cart tables, and the shipping GET writes `SHIPPING_QUOTE`. Retries, prefetches or crawlers can change carts.

Risk: Hand-written authorization is easy to miss
Where: `AuthorizationUtils.authorizeUser`, `MerchantStoreApi.validateUserPermission`
Why: Each controller must call the check itself; a TODO says Spring Security should do it. Flows such as `CatalogApi.createCatalog` show no check (security config not visible).

Risk: Order status errors are swallowed
Where: `OrderFacadeImpl.updateOrderStatus`
Why: A `ServiceException` is only printed. The admin may get success while the status history was not saved.

Risk: Module options can be lost
Where: `ConfigurationModulesLoader.loadIntegrationConfigurations`
Why: It checks `integrationKeys` twice and never checks `integrationOptions` itself. A module with options but no keys loses its options silently.

Risk: Two handlers on one route
Where: `ProductApi.changeProductOrder`, `ProductApi.update`
Why: Both map `PATCH /api/v1/private/product/{id}`. Unless parameters tell them apart, Spring rejects or misroutes calls (inferred).

Risk: Image failures look like missing images
Where: `ImagesController.printImage`
Why: Storage errors are logged and a placeholder image is returned. An S3 or GCP outage would go unnoticed by monitoring.

Risk: Ageing platform
Where: `ShopApplication`
Why: Spring Boot 2.5.12, Java 11 and springfox are old; the last commit is 2025-03-23. Security patches need an upgrade.

=== risks.questions ===
- Do the capture, authorize and refund endpoints work, and how are payments captured or refunded today?
- Which file storage runs in production: local disk, Infinispan, S3 or GCP, and where is it chosen?
- Which product API do the front ends use, v1 or v2, and can the other be retired?
- Which payment and shipping modules are enabled for real stores, and who holds their keys?
- How is the database schema created and changed between releases?
- Is OpenSearch required, and when must `POST /api/v1/private/system/search/index` be run?
- Which facade package, `facade` or `v1`, is the one to extend, and which is being phased out?
- Are the `/services` controllers and the `/static` image URLs still used by any client?

=== controllers ===
- AbstractController: base class for older controllers (inferred from name).
- AuthenticateCustomerApi: customer register, login, token refresh and password change.
- AuthenticateUserApi: admin login and token refresh.
- CacheApi: clears a store's cache entries.
- CatalogApi: admin catalogs and their category entries.
- CategoryApi: public category browsing and admin category create, update, move, delete.
- ConfigurationsApi: payment and shipping configuration endpoints; flows show no project calls.
- ContactApi: sends the store contact form email.
- ContentAdministrationApi: admin file manager for content images and folders.
- ContentApi: content pages, boxes and file uploads, public and admin.
- CustomerApi: admin customer management and the logged-in customer's profile and address.
- CustomerNewsletterApi: newsletter subscribe, update and unsubscribe.
- CustomerReviewApi: reviews about customers.
- DefaultController: returns the app version and build time at `/`.
- FileUploadExceptionAdvice: handles file upload errors such as size limits (inferred from name).
- FilesController: serves static store files and digital product downloads.
- ImagesController: serves product images, logos and content images by URL.
- MarketPlaceApi: marketplace view and new store signup.
- MerchantStoreApi: store create, update, delete, branding, child stores and languages.
- ModulesApi: lists integration modules (inferred from name).
- OptinApi: creates optin definitions such as newsletters.
- OrderApi: checkout, order lists, order details, status and customer changes.
- OrderPaymentApi: payment start, capturable orders, transactions, capture and refund.
- OrderShippingApi: shipping quotes for a cart.
- OrderStatusHistoryApi: reads and adds order status history.
- OrderTotalApi: calculates cart and order totals.
- PaymentApi: lists and configures payment modules for a store.
- ProductApi: version 1 product create, update, delete, list and category links.
- ProductApiV2: version 2 product create, update, read and list.
- ProductAttributeOptionApi: product options, option values and product attributes.
- ProductGroupApi: product groups such as featured items.
- ProductImageApi: product image upload, details, list and delete.
- ProductInventoryApi: product inventory records by product or SKU.
- ProductManufacturerApi: manufacturers, public and admin.
- ProductPriceApi: prices attached to product inventory.
- ProductPropertySetApi: option sets grouped by product type.
- ProductRelationshipApi: related products.
- ProductReviewApi: product reviews.
- ProductTypeApi: product types.
- ProductVariantApi: product variants (SKUs) of a product.
- ProductVariantGroupApi: variant groups and their images.
- ProductVariationApi: variations (option and value pairs) and variant price lookup.
- PublicConfigsApi: public store settings for the storefront.
- ReferencesApi: countries, zones, currencies, languages and measures.
- ResetCustomerPasswordApi: customer password reset by emailed token.
- ResetUserPasswordApi: admin password reset by emailed token.
- RestErrorHandler: turns exceptions into JSON error responses.
- SearchApi: product search and autocomplete.
- SearchToolsApi: triggers search re-indexing.
- SecurityApi: lists security groups and permissions.
- ShippingConfigurationApi: shipping modules, origin address and packages.
- ShippingExpeditionApi: shipping countries and expedition settings.
- ShopErrorController: catch-all `/error` handler.
- ShoppingCartApi: cart create, read, modify, promo and item removal.
- StoreContactRESTController: older store info and contact endpoints under `/services/public`.
- SystemRESTController: older system endpoints for modules and optins.
- TaxClassApi: tax classes.
- TaxRatesApi: tax rates by country and zone.
- UserApi: admin user management, enable flag and password.

=== entities ===
- AbstractUserConnection: base for social login connections (inferred from name).
- AbstractUserConnectionWithCompositeKey: social login connection keyed by a composite key.
- AuditSection: embedded created and modified dates and user.
- Billing: billing address embedded in customers and orders.
- Catalog: a named selection of categories for a store.
- CatalogCategoryEntry: a category entry inside a catalog.
- Category: a product category in a tree, per store.
- CategoryDescription: category name and text per language.
- Content: a content page, box or file record.
- ContentDescription: content text per language.
- Country: a reference country.
- CountryDescription: country name per language.
- CredentialsReset: password reset token and expiry for a customer.
- CreditCard: card details embedded in an order.
- Currency: a reference currency.
- Customer: a shopper account in a store.
- CustomerAttribute: a value of a custom customer option.
- CustomerOptin: a customer's consent to an optin.
- CustomerOption: a custom field definition for customers.
- CustomerOptionDescription: customer option name per language.
- CustomerOptionSet: links customer options to option values.
- CustomerOptionValue: a possible value of a customer option.
- CustomerOptionValueDescription: customer option value name per language.
- CustomerReview: a review written about a customer.
- CustomerReviewDescription: customer review text per language.
- Delivery: delivery address embedded in customers and orders.
- DigitalProduct: a downloadable file attached to a product.
- FileHistory: history of file downloads or uploads (inferred from name).
- GeoZone: a geographic zone grouping.
- GeoZoneDescription: geo zone name per language.
- Group: a security group of admins or customers.
- IntegrationModule: a payment or shipping module definition.
- Language: a supported language.
- Manufacturer: a product brand.
- ManufacturerDescription: brand name and text per language.
- MerchantConfiguration: per-store settings, including encrypted module keys.
- MerchantLog: per-store log entries, such as module errors.
- MerchantStore: a store (tenant), possibly a child of another store.
- Optin: a consent type, such as a newsletter.
- Optionable: shared interface for option-based entities (inferred from name).
- Order: a placed order with status, totals and addresses.
- OrderAccount: a recurring or account-based order record (inferred from name).
- OrderAccountProduct: a product line inside an order account.
- OrderAttribute: extra key-value data on an order.
- OrderProduct: one product line in an order.
- OrderProductAttribute: chosen option on an order line.
- OrderProductDownload: download right for a digital order line.
- OrderProductPrice: price detail of an order line.
- OrderStatusHistory: one status change of an order.
- OrderTotal: one total line, such as subtotal, tax or shipping.
- Permission: a permission granted to groups.
- Product: a catalog product with SKU, size, weight and links.
- ProductAttribute: links a product to an option value, with price.
- ProductAvailability: inventory record with quantity and prices.
- ProductDescription: product name and text per language.
- ProductDimensions: embedded size and weight of inventory.
- ProductImage: a product image or video link.
- ProductImageDescription: image text per language.
- ProductOption: an option such as size or colour.
- ProductOptionDescription: option name per language.
- ProductOptionSet: a set of options for a product type.
- ProductOptionValue: a value of an option, such as large.
- ProductOptionValueDescription: option value name per language.
- ProductPrice: a price of an inventory record.
- ProductPriceDescription: price label per language.
- ProductRelationship: links products, such as related items or groups.
- ProductReview: a customer's review of a product.
- ProductReviewDescription: product review text per language.
- ProductType: a product type that drives option sets.
- ProductTypeDescription: product type name per language.
- ProductVariant: a sellable variant (SKU) of a product.
- ProductVariantGroup: a group of variants sharing images.
- ProductVariantImage: an image of a variant group.
- ProductVariantImageDescription: variant image text per language.
- ProductVariation: an option and value pair defining a variant.
- Quote: a stored shipping quote.
- RemoteUser: a user from an external system (inferred from name).
- ShippingOrigin: the store's ship-from address.
- ShoppingCart: a cart, by code or customer.
- ShoppingCartAttributeItem: chosen option on a cart item.
- ShoppingCartItem: one product line in a cart.
- SystemConfiguration: global system settings.
- SystemNotification: global system notifications.
- TaxClass: a tax category for products.
- TaxRate: a tax rate for a country or zone.
- TaxRateDescription: tax rate name per language.
- Transaction: a payment transaction on an order.
- User: an admin user.
- UserConnection: a social login connection.
- UserConnectionPK: composite key of a user connection.
- Zone: a state or province.
- ZoneDescription: zone name per language.
