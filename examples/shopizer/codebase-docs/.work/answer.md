=== overview.one_line ===
Multi-store e-commerce backend exposing a JSON REST API for storefront and admin clients.

=== overview.what_it_does ===
It stores shops, catalogs, products with variants, stock and prices, customers, carts, orders, payments, shipping settings, tax rules and web content. Storefront and admin clients use it through a REST API. It also serves product images and files, quotes shipping, takes payments through providers and sends emails.

=== overview.users ===
- Shoppers (anonymous): browse catalog and content, fill a cart, get shipping and totals, check out as guest.
- Registered customers: register, log in, manage profile and addresses, check out, read their orders.
- Store administrators: manage products, categories, prices, inventory, content, orders, taxes and shipping.
- Superadmins: manage several stores, child stores, admin users, groups and integration modules.
- Storefront and admin front-end applications (inferred): call the `/api/v1` and `/api/v2` endpoints with JWT tokens.
- Browsers and email clients: load images and files from the `/static/...` URLs.

=== overview.called_by ===
Storefront and admin web clients over REST; browsers fetching `/static` images and files.

=== overview.system ===
One Spring Boot web app (`sm-shop`, `ShopApplication`) with a REST API and one database.

=== overview.uses ===
- Database: MySQL (cloud, gcp, local, mysql profiles); H2 for tests and the docker profile.
- Files: AWS S3, Google Cloud Storage, Infinispan or local file managers behind `FileGet` implementations.
- Mail: AWS SES (`SESEmailSenderImpl`) or JavaMail (`DefaultEmailSenderImpl`), with Freemarker templates.
- Payments: Braintree, Stripe, PayPal, BeanStream and money order, as `PaymentModule` implementations.
- Shipping: UPS, USPS, Canada Post starter, plus custom weight, price and store-pickup rules.
- Search: OpenSearch through the `SearchModule` used by `SearchServiceImpl`.
- Rules: Drools decision tables loaded by `DroolsBeanFactory`.
- Geo: MaxMind GeoIP2 in `GeoLocationImpl`; google-maps-services dependency.

=== overview.features ===
- Catalog: products, variants, options, categories, manufacturers
- Inventory and pricing per product or variant
- Shopping cart with promo codes
- Checkout, orders and order status history
- Payments and shipping quotes through pluggable modules
- Customers, admin users, JWT login and password reset
- CMS pages, boxes and image files
- Multi-store setup, taxes and store configuration

=== overview.terms ===
- salesmanager: root package of all code (`com.salesmanager`); likely an older product name (inferred), ask the team.
- Readable / Persistable: `Readable*` classes are API output models; `Persistable*` classes are API input models.
- availability: an inventory record (`ProductAvailability`) holding quantity, order limits, region and prices for a product or variant.
- variation vs variant: `ProductVariation` is an option/value pair; `ProductVariant` is a sellable sku built from variations.
- lineage: category path string such as "/1/5/", used to find a category's whole subtree.
- nick: the customer's login name; set from the email address at registration and checkout.
- optin: a consent campaign (`Optin`); `CustomerOptin` records who subscribed, e.g. newsletter.
- retailer: flag on `MerchantStore` next to parent/child stores; exact meaning unclear from the code, ask the team.

=== overview.modules ===
- `sm-core-model`: JPA entities such as `Product`, `Order`, `Customer`, `MerchantStore`.
- `sm-core`: business services, Spring Data repositories, payment, shipping and CMS integration modules.
- `sm-core-modules`: shared integration contracts and constants, e.g. `IntegrationException` (inferred from package names).
- `sm-shop-model`: REST input and output models (`Persistable*`, `Readable*`).
- `sm-shop`: the Spring Boot app: controllers, facades, mappers, populators, security, email utilities.
- `com.salesmanager.shop.store.api`: REST controllers, split into `v0`, `v1` and `v2`.
- `com.salesmanager.shop.store.facade` and `com.salesmanager.shop.store.controller.*.facade`: two parallel facade packages.
- `com.salesmanager.shop.mapper` and `com.salesmanager.shop.populator`: converters between API models and entities.
- `com.salesmanager.core.business.services`: services, most extending `SalesManagerEntityServiceImpl`.

=== overview.start_files ===
- sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/order/OrderApi.java: both checkout entry points and order admin.
- sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java: checkout orchestration, totals check, shipping and notifications.
- sm-core/src/main/java/com/salesmanager/core/business/services/order/OrderServiceImpl.java: payment, order save and inventory decrement.
- sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java: generic CRUD base behind most services.

=== architecture.summary ===
A request hits a controller in `sm-shop`, which receives the resolved `MerchantStore` and `Language`. The controller calls a facade. The facade converts input with mappers or populators, calls `sm-core` services, and converts results to `Readable*` models. Services use Spring Data repositories and plug-in modules for payment, shipping, files, mail and search.

=== architecture.layers ===
- Controllers: `com.salesmanager.shop.store.api.v1`/`v2`. `/private` means admin, `/auth` means logged-in customer (inferred). `MerchantStore` and `Language` arrive as hidden `store`/`lang` parameters.
- Legacy controllers: `store.api.v0` and `FilesController`/`ImagesController`. They return `AjaxResponse` or bytes and handle errors themselves, not through `RestErrorHandler`.
- Facades: two packages with same-named classes, e.g. `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`. Check which interface a controller injects before editing.
- Mappers and populators: turn `Persistable*` into entities and entities into `Readable*`. Several look up the database and throw `ConversionException` for bad codes.
- Services: `sm-core` `core.business.services`, most extending `SalesManagerEntityServiceImpl`. Nearly every query takes a `MerchantStore`; forgetting it leaks data across stores.
- Repositories: Spring Data interfaces plus `*RepositoryImpl` classes with hand-written queries. Many entities have a second `Pageable*Repository` for paged lists.
- Integration modules: `PaymentModule` and `ShippingQuoteModule` implementations, chosen by module code. Per-store settings are JSON, encrypted, in `MERCHANT_CONFIGURATION`.
- Entities: `sm-core-model`. Most own an `AuditSection` and a `MerchantStore`; texts live in `*Description` entities per `Language`.

=== architecture.cross_cutting ===
- Security: JWT tokens from `JWTTokenUtil`; some controllers also check groups through `UserFacadeImpl.authorizedGroup` or `AuthorizationUtils.authorizeUser`.
- Transactions: `@Transactional` appears only on `ShoppingCartServiceImpl` methods in the digest; elsewhere boundaries are not visible.
- Error handling: `RestErrorHandler` maps exceptions to JSON `ErrorEntity`: 400 for runtime/conversion, 401 unauthorized, 404 not found, else 500.
- Caching: Spring Cache through `CacheUtils`; `@Cacheable` on country and language lookups; `CacheApi.clearCache` evicts per store.
- Validation: `@Valid` on request bodies, plus `Validate.notNull` checks in facades, mappers and services.
- Async and events: emails sent from `@Async` methods in `EmailTemplatesUtils`; product image events published by `ProductImageServiceImpl` and `PublishProductAspect`.
- Secrets: module configurations are encrypted and decrypted by `EncryptionImpl` before storing in merchant configuration.
- Localisation: labels come from `LabelUtils`; entity texts are per-language description rows.

=== architecture.feature_map ===
- Products v1: `ProductApi`, `ProductCommonFacadeImpl`, `PersistableProductMapper`, `ProductServiceImpl`, `Product`
- Products v2 and variants: `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi`, `PersistableProductVariantMapper`, `ProductVariant`
- Options and attributes: `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `PersistableProductAttributeMapper`, `ProductAttribute`
- Inventory and prices: `ProductInventoryApi`, `ProductPriceApi`, `PersistableInventoryMapper`, `ProductAvailability`, `ProductPrice`
- Categories and catalogs: `CategoryApi`, `CatalogApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `Category`, `Catalog`
- Cart: `ShoppingCartApi`, `facade.ShoppingCartFacadeImpl`, `ReadableShoppingCartMapper`, `ShoppingCartServiceImpl`, `ShoppingCart`
- Checkout and orders: `OrderApi`, `facade.OrderFacadeImpl`, `OrderServiceImpl`, `Order`
- Payments: `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `PaymentModule`, `Transaction`
- Shipping: `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingFacadeImpl`, `ShippingServiceImpl`, `Quote`
- Taxes: `TaxClassApi`, `TaxRatesApi`, `TaxServiceImpl`, `TaxClass`, `TaxRate`
- Customers and auth: `CustomerApi`, `AuthenticateCustomerApi`, `facade.CustomerFacadeImpl`, `CustomerServiceImpl`, `Customer`
- Admin users and security: `UserApi`, `AuthenticateUserApi`, `SecurityApi`, `UserFacadeImpl`, `User`, `Group`
- Stores: `MerchantStoreApi`, `StoreFacadeImpl`, `MerchantStore`, `MerchantConfiguration`
- Content: `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`
- Reviews and marketing: `ProductReviewApi`, `CustomerReviewApi`, `OptinApi`, `CustomerNewsletterApi`, `ProductReview`, `Optin`

=== architecture.exceptions ===
- `OrderApi.checkout` (auth variant): catches every exception and returns 503 with null, bypassing `RestErrorHandler`.
- `OrderApi`: calls `CustomerService` and `ShoppingCartService` directly instead of going only through facades.
- `StoreContactRESTController` and `SystemRESTController`: old v0 style, `AjaxResponse` plus `response.sendError`; several methods do nothing.
- `ContentApi.addFolder`: mapped as DELETE `/content/folder`, returns 201, and has an empty body.
- `ShippingFacadeImpl.createPackage`: shipping packages live inside the shipping configuration JSON, not in their own table.
- `ReadableProductPopulator` and `ReadableProductMapper`: two copies of product-to-output conversion, v1 and v2, already drifting apart.
- `CategoryApi` checks admin groups in the controller; `ProductApi.create` and `CustomerApi.update` show no such check.
- GET `/api/v1/auth/cart/{code}/shipping` and GET cart endpoints write cart and quote tables, despite being reads.

=== data.story ===
- Almost every record belongs to a `MerchantStore`; services filter by it, and stores can have a parent store.
- A `Product` holds catalog data, but stock and prices sit in `ProductAvailability` rows, which variants can also own.
- A `ShoppingCart` is found by its code; lines keep product id and sku, and a customer id once someone logs in.
- Checkout copies cart lines into the `Order`: names, prices, attributes and addresses are copies, so later catalog changes do not alter orders.
- `Order` stores the customer as a plain id; guest checkouts still create a `Customer` row during order processing.
- Each payment call leaves a `Transaction` linked to the order; payment and shipping module settings are encrypted JSON in merchant configuration.

=== flows ===
Flow: Logged-in customer checkout
Trigger: POST `/api/v1/auth/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `CustomerServiceImpl.getByNick` loads the customer from the principal name.
2. `ShoppingCartServiceImpl.getByCode` loads the cart; missing cart throws `ResourceNotFoundException`.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and copies lines with `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` loads the chosen quote, when a quote id is sent.
5. `OrderServiceImpl.caculateOrderTotal` recalculates; a different `Payment.amount` throws `ConversionException`.
6. `OrderServiceImpl.processOrder` charges through `PaymentServiceImpl.processPayment`, saves the order and transactions, decrements stock.
7. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` stores the order id on the cart.
8. `facade.OrderFacadeImpl.notify` sends email when `ORDER_EMAIL_API` is "true".
9. `order.OrderFacadeImpl.orderConfirmation` builds the response.
Reads: `CUSTOMER`, `SHOPPING_CART`, `SHIPPING_QUOTE`, `TAX_RATE`, `TAX_CLASS`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT_DIGITAL`, `CURRENCY`.
Writes: `ORDERS`, `ORDER_PRODUCT` and its children, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `PRODUCT_AVAILABILITY`, `SHOPPING_CART`, `CUSTOMER`, `MERCHANT_LOG`.
Outside calls: payment provider through `PaymentModule.authorize` or `authorizeAndCapture`; mail server.
On failure: any exception is logged and answered with 503 and an empty body. A payment may already be taken (inferred).

Flow: Guest checkout
Trigger: POST `/api/v1/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. If a password is sent, `CredentialsServiceImpl.validateCredentials` checks it.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds a `Customer` with `CustomerPopulator.populate`.
4. With a password, the customer becomes non-anonymous; `checkIfUserExists` blocks duplicates with a 409.
5. `facade.OrderFacadeImpl.processOrder` runs the same steps as the logged-in checkout.
6. Inside, an existing nick without customer id makes the customer anonymous again.
7. `order.OrderFacadeImpl.orderConfirmation` builds the response.
Reads: same as logged-in checkout, plus `COUNTRY`, `ZONE`, `CUSTOMER_OPTION`, `CUSTOMER_OPTION_VALUE`.
Writes: same tables as logged-in checkout, including a new `CUSTOMER` row.
Outside calls: payment provider; mail server.
On failure: `CredentialsException` becomes a 412; others become `ServiceRuntimeException`, answered 400 by `RestErrorHandler`.

Flow: Add to and change a cart
Trigger: POST `/api/v1/cart` -> `ShoppingCartApi.addToCart`; PUT `/api/v1/cart/{code}` -> `ShoppingCartApi.modifyCart`
Steps:
1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode`.
2. `createCartItem` loads the product by sku and rejects other stores, unavailable items, zero stock or future dates.
3. `readableShoppingCart` adds the item or raises quantity of an identical line without attributes.
4. For changes, `modifyCart` sets the new quantity; quantity 0 calls `ShoppingCartServiceImpl.deleteShoppingCartItem`.
5. A promo code is stored with its date when the cart has none.
6. The cart is saved, reloaded and priced by `shoppingCartCalculationService.calculate`.
7. `ReadableShoppingCartMapper.convert` returns lines, totals and promo state.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`.
Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: none.
On failure: `ResourceNotFoundException` gives 404; plain `Exception` for unavailable items reaches the generic 500 handler.

Flow: Shipping quote for a cart
Trigger: POST `/api/v1/cart/{code}/shipping` -> `OrderShippingApi.shipping`
Steps:
1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart; `CountryServiceImpl.getByCode` resolves the delivery country.
2. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products via `ShoppingCartServiceImpl.createShippingProduct`.
3. `ShippingServiceImpl.getShippingQuote` loads configuration and origin, falling back to the store address.
4. It rejects countries outside national or supported lists, and picks the first active non-processor module.
5. Free shipping above the configured total returns early.
6. Pre-processors may switch module; the module's `getShippingQuotes` returns options.
7. One option is selected by price type; post-processors run.
8. Each option is saved as a quote row with the cart id.
9. `getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the answer.
Reads: `COUNTRY`, `SHIPING_ORIGIN`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Writes: `SHIPPING_QUOTE`, `SHOPPING_CART` tables, `MERCHANT_LOG`.
Outside calls: carrier APIs such as USPS over HTTP in `USPSShippingQuote.getShippingQuotes`.
On failure: module errors are logged and swallowed; other errors become `ServiceException`.

Flow: Payment initialisation
Trigger: POST `/api/v1/cart/{code}/payment/init` -> `OrderPaymentApi.init`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `PersistablePaymentPopulator.populate` builds the payment model.
3. `PaymentServiceImpl.initTransaction` loads configured modules from merchant configuration.
4. It rejects missing, unconfigured or inactive modules.
5. The module's `initTransaction` starts the provider transaction.
6. `transactionService.save` stores the result.
7. `ReadableTransactionPopulator.populate` formats the response.
Reads: `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `CUSTOMER` (auth variant).
Writes: `SM_TRANSACTION`, `SHOPPING_CART` tables.
Outside calls: payment provider SDK, e.g. Stripe, Braintree or PayPal.
On failure: `ServiceException` with the module name; mapping to HTTP status depends on the controller (not shown).

Flow: Customer registration and login
Trigger: POST `/api/v1/customer/register` -> `AuthenticateCustomerApi.register`; POST `/api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`
Steps:
1. Registration sets user name to email; `checkIfUserExists` returns 409 for duplicates.
2. Billing country is required by `Validate.notNull`.
3. `facade.CustomerFacadeImpl.registerCustomer` builds the model and calls `CustomerServiceImpl.saveOrUpdate`.
4. The `AuthenticationManager` authenticates the new credentials.
5. `UserDetailsService.loadUserByUsername` reloads the user.
6. `JWTTokenUtil.generateToken` returns the token with the customer id.
7. Login runs steps 4 to 6 only.
Reads: `COUNTRY`, `ZONE`, `LANGUAGE`, `SM_GROUP`, `CUSTOMER_OPTION`, `CUSTOMER_OPTION_VALUE`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: none visible.
On failure: registration auth failure returns 404; bad login returns 401; other login errors return 500.

Flow: Create a product (v1)
Trigger: POST `/api/v1/private/product` -> `ProductApi.create`
Steps:
1. `ProductCommonFacadeImpl.saveProduct` loads an existing product when an id is given.
2. `PersistableProductMapper.merge` sets sku, manufacturer, type, descriptions, categories, variants, inventory and images.
3. Unknown manufacturer, type, language or category codes throw `ConversionException`.
4. Without inventory, a default availability is taken from the variants.
5. `ProductServiceImpl.saveProduct` requires at least one availability and creates or updates the product.
6. New images go to file storage through `productImageService.addProductImage`; dropped images are deleted.
Reads: `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`, `PRODUCT_VARIATION`.
Writes: `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_IMAGE`, `PRODUCT_VARIANT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_RELATIONSHIP`.
Outside calls: product file storage (S3, GCP or Infinispan, depending on configuration).
On failure: mapping errors become `ConversionRuntimeException` (400); image save errors are only logged.

Flow: Delete a category
Trigger: DELETE `/api/v1/private/category/{id}` -> `CategoryApi.delete`
Steps:
1. `UserFacadeImpl.authenticatedUser` and `authorizedGroup` require superadmin, admin, catalogue or retail admin.
2. `CategoryFacadeImpl.deleteCategory` loads the category.
3. `CategoryServiceImpl.delete` collects all subcategories by lineage.
4. It loads products of those categories.
5. Products in several categories lose these categories; products only there are deleted.
6. `ProductServiceImpl.delete` removes images, reviews and relationships, then the product.
7. The category row is deleted.
Reads: `LANGUAGE`, `PERMISSION`, `USERS`.
Writes: `CATEGORY`, `CATEGORY_DESCRIPTION`, `PRODUCT` and its child tables, `PRODUCT_REVIEW`, `PRODUCT_RELATIONSHIP`.
Outside calls: file storage, removing product images.
On failure: `UnauthorizedException` gives 401; service errors propagate to `RestErrorHandler`.

Flow: Change order status
Trigger: PUT `/api/v1/private/orders/{id}/status` -> `OrderApi.updateOrderStatus`
Steps:
1. `AuthorizationUtils.authenticatedUser` and `authorizeUser` require an order-capable admin group for this store.
2. `OrderServiceImpl.getOrder` loads the order; missing order gives a 412.
3. `OrderStatus.valueOf` parses the raw request body.
4. `facade.OrderFacadeImpl.updateOrderStatus` returns early when status is unchanged.
5. It creates a history entry with a localized comment.
6. `OrderServiceImpl.addOrderStatusHistory` saves it.
Reads: `ORDERS`, `USERS`, `PERMISSION`, `MERCHANT_STORE`, `LANGUAGE`.
Writes: `ORDERS`, `ORDER_STATUS_HISTORY` and other order tables.
Outside calls: none; the customer is not notified (`setCustomerNotified(0)`).
On failure: an invalid status gives 500; save errors are printed and swallowed, so the caller sees success.

Flow: Configure a payment module
Trigger: POST `/api/v1/private/modules/payment` -> `PaymentApi.configure`
Steps:
1. `PaymentServiceImpl.getPaymentMethods` lists available modules from `ModuleConfigurationServiceImpl`.
2. `getPaymentModulesConfigured` reads current settings.
3. `savePaymentModuleConfiguration` asks the module to `validateModuleConfiguration`.
4. It decrypts existing settings with `EncryptionImpl.decrypt` and parses them.
5. The module entry is replaced and the map serialised to JSON.
6. The JSON is encrypted and saved through `MerchantConfigurationServiceImpl.saveOrUpdate`.
Reads: `MODULE_CONFIGURATION`, `MERCHANT_CONFIGURATION`.
Writes: `MERCHANT_CONFIGURATION`.
Outside calls: none.
On failure: `IntegrationException` from validation is rethrown; other errors become `ServiceException`.

=== risks ===
Risk: Stock decremented on the wrong product
Where: `OrderServiceImpl.process`
Why: It calls `productService.getById(orderProduct.getId())`, an order line id, so stock changes the wrong product or fails after payment.

Risk: Payment taken before the order is saved
Where: `OrderServiceImpl.process`
Why: `processPayment` runs first; later failures leave a charged customer without an order, and `OrderApi.checkout` hides the error.

Risk: Tax basis and tax totals likely wrong
Where: `TaxServiceImpl.calculateTax`
Why: It compares `name()` strings to enum values, so shipping-address basis never applies; consolidation discards the summed amount.

Risk: Admin endpoints without visible authorization
Where: `ProductApi.create`, `CustomerApi.update`, `CustomerReviewApi.create`
Why: Only some controllers check groups; protection then depends on security configuration the analysis did not show.

Risk: Plaintext password sent by email
Where: `EmailTemplatesUtils.sendRegistrationEmail`
Why: It puts `customer.getPassword()` into the email template tokens.

Risk: Generic error handler can crash
Where: `RestErrorHandler.handleServiceException(Exception)`
Why: `Objects.requireNonNull(exception.getCause())` throws for exceptions without a cause, hiding the original error.

Risk: Deleting a category deletes products
Where: `CategoryServiceImpl.delete`
Why: Products only in the deleted subtree are removed with images and reviews; the multi-category check reads the stale `product`.

Risk: Admin self-edit check never matches
Where: `UserFacadeImpl.update`
Why: `authenticatedUser.equals(adminName)` compares a String to a `User`, so the "own profile" store rule never runs.

Risk: Order quantity limits swapped
Where: `PersistableInventoryMapper.merge`
Why: Minimum is set from the maximum and maximum from the minimum, breaking order quantity rules.

Risk: Endpoints that look real but do nothing
Where: `OrderPaymentApi.capturePayment`, `OrderPaymentApi.refundPayment`, `MarketPlaceApi.signup`, `ConfigurationsApi.create`
Why: They return null or empty; clients may believe captures, refunds or signups happened.

=== risks.questions ===
- Is charging before saving the order intended, and how are failed checkouts refunded today?
- Which security configuration protects `/private` and `/auth` paths, and which groups should each endpoint require?
- Which file manager (S3, GCP, Infinispan, local) and mail sender run in production?
- Which facade package is canonical: `store.controller.*.facade` or `store.facade.*`?
- Are capture, authorize and refund handled elsewhere, or still to be built?
- Is the v1 product API being retired in favour of v2 and variants?
- What does "salesmanager" refer to, and what does the `retailer` store flag mean?
- Where is `ORDER_EMAIL_API` set, and is it enabled in production?

=== controllers ===
- AbstractController: base class for older web controllers (inferred; no detail in the digest).
- AuthenticateCustomerApi: customer registration, login, token refresh and password change.
- AuthenticateUserApi: admin user login and JWT token refresh.
- CacheApi: clears one cache key or all cache entries of a store.
- CatalogApi: admin management of catalogs and their category entries.
- CategoryApi: public category reads; admin create, update, move, hide and delete.
- ConfigurationsApi: payment and shipping configuration endpoints that currently return null.
- ContactApi: sends the store contact form by email.
- ContentAdministrationApi: admin file browser to list, upload, rename and remove content images.
- ContentApi: CMS pages, boxes and files; public reads and admin writes.
- CustomerApi: admin customer management plus the logged-in customer's profile and address.
- CustomerNewsletterApi: newsletter opt-in; update and delete throw unsupported.
- CustomerReviewApi: reviews written about customers.
- DefaultController: root endpoint returning application version and build timestamp.
- FileUploadExceptionAdvice: handles file upload errors (inferred from name).
- FilesController: serves static store files and admin digital product downloads.
- ImagesController: serves store and product images, or a placeholder when missing.
- MarketPlaceApi: marketplace metadata; store signup endpoints are unfinished.
- MerchantStoreApi: store management, marketing, logo, child stores and languages.
- ModulesApi: integration module listing (inferred from name; no flow in digest).
- OptinApi: admin creation of opt-in campaigns.
- OrderApi: checkout, customer and admin order lists, order status and customer updates.
- OrderPaymentApi: payment init, transactions, capturable orders; capture, authorize, refund are stubs.
- OrderShippingApi: shipping quotes and summaries for a cart.
- OrderStatusHistoryApi: reads and adds order status history.
- OrderTotalApi: computes cart totals with shipping and tax.
- PaymentApi: lists and configures payment modules per store.
- ProductApi: v1 product create, update, delete, listing and category links.
- ProductApiV2: v2 product definitions with variants and inventory.
- ProductAttributeOptionApi: product options, option values and product attributes.
- ProductGroupApi: named product groups built on product relationships.
- ProductImageApi: upload, list, update and delete product images.
- ProductInventoryApi: inventory records of a product or sku.
- ProductManufacturerApi: manufacturer management and lists by store or category.
- ProductPriceApi: prices attached to inventory records.
- ProductPropertySetApi: option sets tied to product types.
- ProductRelationshipApi: related products of a product.
- ProductReviewApi: product reviews.
- ProductTypeApi: product types.
- ProductVariantApi: sellable variants of a product.
- ProductVariantGroupApi: variant groups and their shared images.
- ProductVariationApi: variations (option/value pairs) and variant price calculation.
- PublicConfigsApi: public store configuration flags for the storefront.
- ReferencesApi: countries, zones, languages, currencies and measures.
- ResetCustomerPasswordApi: customer password reset through an emailed token.
- ResetUserPasswordApi: admin user password reset through an emailed token.
- RestErrorHandler: turns exceptions into JSON error bodies and HTTP codes.
- SearchApi: product search and autocomplete.
- SearchToolsApi: admin trigger to rebuild the search index.
- SecurityApi: lists security groups and permissions.
- ShippingConfigurationApi: shipping modules, shipping origin and packages.
- ShippingExpeditionApi: shipping expedition settings and ship-to countries.
- ShopErrorController: catch-all `/error` handler.
- ShoppingCartApi: cart create, read, modify, item delete and promo codes.
- StoreContactRESTController: legacy v0 store read (returns null) and contact email.
- SystemRESTController: legacy v0 integration module import; optin endpoints do nothing.
- TaxClassApi: tax classes.
- TaxRatesApi: tax rates.
- UserApi: admin user management, enabling and password change.

=== entities ===
- AbstractUserConnection: base for social login connections (inferred from name).
- AbstractUserConnectionWithCompositeKey: social connection mapped to `USERCONNECTION` with composite key.
- AuditSection: embedded creation and modification dates and user.
- Billing: embedded billing address of a customer or order.
- Catalog: named, store-owned grouping of categories.
- CatalogCategoryEntry: one category placed in a catalog.
- Category: hierarchical product category with lineage and depth.
- CategoryDescription: per-language category name and SEO texts.
- Content: CMS page or box of a store.
- ContentDescription: per-language CMS text and SEO fields.
- Country: country with ISO code and zones.
- CountryDescription: per-language country name.
- CredentialsReset: embedded password reset token and expiry.
- CreditCard: embedded card details on an order.
- Currency: currency with code and name.
- Customer: shopper account, addresses, groups and login nick.
- CustomerAttribute: value of a custom customer option for a customer.
- CustomerOptin: a person's subscription to an opt-in campaign.
- CustomerOption: custom customer field definition per store.
- CustomerOptionDescription: per-language name of a customer option.
- CustomerOptionSet: links a customer option to a value.
- CustomerOptionValue: allowed value of a customer option.
- CustomerOptionValueDescription: per-language name of a customer option value.
- CustomerReview: rating one customer gives about another.
- CustomerReviewDescription: per-language text of a customer review.
- Delivery: embedded shipping address of a customer, order or quote.
- DigitalProduct: downloadable file attached to a product.
- FileHistory: store file size and download accounting.
- GeoZone: group of countries.
- GeoZoneDescription: per-language geo zone name.
- Group: security group of users or customers with permissions.
- IntegrationModule: available payment or shipping module definition.
- Language: supported language with code.
- Manufacturer: product brand of a store.
- ManufacturerDescription: per-language manufacturer name and URL.
- MerchantConfiguration: store key/value settings, including encrypted module JSON.
- MerchantLog: store log messages from modules.
- MerchantStore: a shop, owner of most data, with optional parent store.
- Optin: opt-in campaign such as a newsletter.
- Optionable: shared contract for option-like entities (inferred from name).
- Order: placed order with copied addresses, totals and status.
- OrderAccount: billing account for recurring order charges (inferred).
- OrderAccountProduct: product line within an order account.
- OrderAttribute: key/value extra data on an order.
- OrderProduct: copied product line of an order.
- OrderProductAttribute: copied option chosen for an order line.
- OrderProductDownload: download right for a digital order line.
- OrderProductPrice: copied price details of an order line.
- OrderStatusHistory: status change entry with date and comment.
- OrderTotal: subtotal, tax, shipping or total line of an order.
- Permission: named permission granted to groups.
- Product: catalog item with sku, dimensions, categories and variants.
- ProductAttribute: product's option value, price and weight adjustments.
- ProductAvailability: inventory record with quantity, limits, region and prices.
- ProductDescription: per-language product name and SEO texts.
- ProductDimensions: embedded size and weight of an inventory record.
- ProductImage: product image or video URL.
- ProductImageDescription: per-language alt text of a product image.
- ProductOption: option such as color or size per store.
- ProductOptionDescription: per-language option name.
- ProductOptionSet: option and values allowed for product types.
- ProductOptionValue: value of an option, such as red.
- ProductOptionValueDescription: per-language option value name.
- ProductPrice: price, with special price and dates, of an inventory record.
- ProductPriceDescription: per-language price label.
- ProductRelationship: link between products, also used for product groups.
- ProductReview: customer rating of a product.
- ProductReviewDescription: per-language review text.
- ProductType: kind of product with add-to-cart rule.
- ProductTypeDescription: per-language product type name.
- ProductVariant: sellable sku of a product built from variations.
- ProductVariantGroup: group of variants sharing images.
- ProductVariantImage: image of a variant group.
- ProductVariantImageDescription: per-language alt text of a variant image.
- ProductVariation: option plus option value pair used by variants.
- Quote: saved shipping option offered for a cart.
- RemoteUser: external user record (unclear from the digest).
- ShippingOrigin: store address shipments start from.
- ShoppingCart: cart identified by code, optional customer and order.
- ShoppingCartAttributeItem: option chosen for a cart line.
- ShoppingCartItem: product line in a cart with quantity and sku.
- SystemConfiguration: global key/value settings.
- SystemNotification: timed message for a store or user.
- TaxClass: tax category assigned to products.
- TaxRate: rate per country, zone and tax class, optionally compounded.
- TaxRateDescription: per-language tax rate label.
- Transaction: payment transaction of an order with type and amount.
- User: admin user with groups and store.
- UserConnection: social login connection row.
- UserConnectionPK: composite key of a social connection.
- Zone: state or province of a country.
- ZoneDescription: per-language zone name.
