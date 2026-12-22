=== overview.one_line ===
Backend for running one or more online shops, used through a REST API.

=== overview.what_it_does ===
It stores shops, products, stock, prices, customers, carts, orders and page content. Shoppers browse, fill a cart, get shipping and tax totals, and pay. Staff manage the catalog, orders, taxes, shipping and users. Everything goes through a REST API, plus URLs that serve images and files. No shop screens appear in the analysed code.

=== overview.users ===
- Shoppers: browse products, fill a cart, check out and leave their details
- Registered customers: log in, see their orders and cart, change address and password
- Store staff: manage products, stock, prices, orders, content, taxes and shipping
- Platform administrators: manage stores, users and groups across all shops
- Storefront and admin applications: call the REST API on behalf of these people (inferred)
- System integrators: register payment and shipping modules through the `/services/private/system` URLs (inferred)

=== overview.called_by ===
Storefront and admin front ends (inferred), browsers loading images, and system scripts (inferred)

=== overview.system ===
One Spring Boot web application with a REST API

=== overview.uses ===
- Database: MySQL in most profiles, H2 for tests and docker
- Payments: Stripe, PayPal, Braintree, Beanstream, plus offline money orders
- Shipping rates: UPS, USPS, Canada Post (from the dependency list)
- Files and images: Amazon S3, Google Cloud Storage, local disk or Infinispan
- Mail: Amazon SES or an SMTP server
- Search: OpenSearch, through the Shopizer search starter
- Location: MaxMind GeoIP for addresses, Google Maps services (from the dependency list)
- Rules: Drools, run inside the application

=== overview.features ===
- Several stores in one installation, with parent and child stores
- Product catalog with categories, brands, options and variants
- Stock and prices per product or variant
- Cart, promo codes, shipping quotes and taxes
- Checkout, payments and order history
- Customer accounts, reviews and newsletter sign-up
- Page content, images and downloadable files
- Staff users, groups and permissions

=== overview.terms ===
- salesmanager: the root package name, `com.salesmanager`; it means the whole Shopizer product, not a sales role
- persistable and readable: `Persistable...` classes are API input, `Readable...` classes are API output; neither is a database entity
- populator and mapper: two styles of the same job, copying between entities and API objects; `ReadableProductPopulator` and `ReadableProductMapper` both exist
- option and attribute: an option is a reusable choice such as a size; an attribute attaches one option value to one product
- variation and variant: a variation is one reusable option and value pair; a variant is a sellable version of one product
- reference: shared lookup data such as countries, zones, languages and currencies, not a code reference
- cms: the storage code for files and images (S3, Google, local, Infinispan), not page editing
- tiles: unclear from the code, ask the team

=== overview.modules ===
- `sm-core-model`: database entities and shared model classes
- `sm-core`: services, repositories, and the payment, shipping, mail, file and search integrations
- `sm-core-modules`: shared contracts for pluggable modules (inferred from its name and constants)
- `sm-shop-model`: the input and output objects of the REST API
- `sm-shop`: the web application: controllers, facades, mappers, security and startup

=== overview.start_files ===
- `sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java`: the main class that starts everything
- `sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java`: checkout, the most important business flow
- `sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/Product.java`: the centre of the catalog data
- `sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java`: the save and delete code most services inherit

=== architecture.summary ===
The code is layered, not split by feature. A controller in `sm-shop` receives the request and calls a facade. The facade converts API objects to entities and calls services in `sm-core`. Services use Spring Data repositories, or a payment, shipping or file module. On the way back, a mapper or populator builds the `Readable...` response.

=== architecture.layers ===
- Controllers: receive HTTP calls, in `sm-shop` under `store.api.v1` and similar packages. `/private/` in a URL marks staff calls, `/auth/` marks logged-in customers (inferred).
- Facades: join several services into one use case, in `sm-shop`. Check the package: two `OrderFacadeImpl`, `CustomerFacadeImpl` and `ShoppingCartFacadeImpl` classes exist.
- Mappers and populators: convert between entities and API objects, in `sm-shop`. A null `Language` means return all translations, as `ReadableCategoryMapper.convert` shows.
- Services: hold business rules, in `sm-core` under `business.services`. Most inherit save and delete from `SalesManagerEntityServiceImpl`, where `create` and `update` both just call `save`.
- Repositories: Spring Data interfaces in `sm-core`. Paged queries live in separate `Pageable...` interfaces. Pass the store, because it scopes most results.
- Entities: JPA classes in `sm-core-model`. Do not return them from an endpoint; convert them to a `Readable...` class first.
- Payment and shipping modules: implement `PaymentModule` or `ShippingQuoteModule` in `sm-core`. Each store's settings for them are encrypted JSON in `MERCHANT_CONFIGURATION`.
- File storage: classes behind `ContentAssetsManager` in `sm-core`. Several implementations exist, so find which one your environment configures before debugging.

=== architecture.cross_cutting ===
- Security: login returns a JWT built by `JWTTokenUtil`; staff calls then check group and store through `AuthorizationUtils`.
- Transactions: few are visible; `ShoppingCartServiceImpl` marks its methods, and generic saves flush at once in `SalesManagerEntityServiceImpl`.
- Error handling: `RestErrorHandler` turns exceptions into a JSON error with status 400, 401, 404 or 500.
- Caching: country and language lookups use `@Cacheable`; `CacheUtils` handles manual entries, and `CacheApi` clears them per store.
- Validation: payment and shipping settings are checked by each module's `validateModuleConfiguration`; request validation is not visible in the digest.
- Events: `PublishProductAspect` publishes product changes, and `IndexProductEventListener` reloads the product for search indexing (inferred).
- Async work: customer and order emails run in the background with `@Async`, so failures do not reach the caller (inferred).
- Languages: translated text sits in separate `...Description` rows, chosen by the request's `Language`.

=== architecture.feature_map ===
- Stores: `MerchantStoreApi`, `StoreFacadeImpl`, `MerchantStore`
- Products: `ProductApi`, `ProductApiV2`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`
- Variants: `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`
- Options and attributes: `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOption`, `ProductAttribute`
- Stock and prices: `ProductInventoryApi`, `ProductPriceApi`, `ProductAvailability`, `ProductPrice`
- Categories: `CategoryApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `Category`
- Cart: `ShoppingCartApi`, `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`
- Orders: `OrderApi`, `facade.OrderFacadeImpl`, `OrderServiceImpl`, `Order`
- Payments: `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `Transaction`
- Shipping: `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingServiceImpl`, `Quote`
- Taxes: `TaxClassApi`, `TaxRatesApi`, `TaxFacadeImpl`, `TaxRate`
- Customers: `CustomerApi`, `AuthenticateCustomerApi`, `facade.CustomerFacadeImpl`, `Customer`
- Staff users: `UserApi`, `AuthenticateUserApi`, `UserFacadeImpl`, `User`
- Content and files: `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`
- Search: `SearchApi`, `SearchToolsApi`, `SearchServiceImpl`

=== architecture.exceptions ===
- `ContentApi.addFolder`: named "add" but mapped to `DELETE /api/v1/content/folder`, returns 201, and its body is empty.
- `ShoppingCartApi.getByCode`: a GET request that may write the cart tables.
- `ImagesController.printImage`: comments show `size=small`, but the code only matches uppercase `SMALL`; lowercase returns the large image.
- `ConfigurationModulesLoader.loadIntegrationConfigurations`: reads `integrationOptions` only when `integrationKeys` is present, probably a copy-paste slip (inferred).
- `ProductImageApi.deleteImage`: calls the generic entity service directly, without a facade.
- `ReadableProductPopulator`: the caller must set its services by hand, unlike the Spring-managed `ReadableProductMapper`.
- `SystemRESTController` and `StoreContactRESTController`: use `/services/...` URLs instead of the versioned `/api/...` ones.
- `SearchToolsApi.contact`: the name says contact, but the endpoint is `POST /api/v1/private/system/search/index`.

=== data.story ===
- Almost everything belongs to a `MerchantStore`, so a query that forgets the store can mix data from different shops.
- A `Product` is what a shop sells, but its stock and prices are kept in `ProductAvailability`, so change them there.
- A `ProductVariant` is one sellable version of a product, with its own SKU and its own `ProductAvailability` rows.
- A `ShoppingCart` points to products by id and SKU, so catalog changes can still affect an open cart (inferred).
- Checkout turns a `ShoppingCart` into an `Order`; each keeps the other's code or id as a plain value, not a database link.
- An `Order` copies product names, SKUs, prices and addresses, and keeps only the `Customer` id, so later edits do not change old orders.

=== flows ===
Flow: Guest checkout
Trigger: `POST /api/v1/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart by its code.
2. `CredentialsServiceImpl.validateCredentials` checks the password, for shoppers who create an account (inferred).
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds the customer and can save it.
4. `facade.OrderFacadeImpl.processOrder` runs the order, using the steps below.
5. `OrderProductPopulator.populate` copies each cart line into an order line.
6. `ShippingQuoteServiceImpl.getShippingSummary` finds the shipping quote chosen earlier.
7. `OrderServiceImpl.caculateOrderTotal` works out totals and tax. The misspelled name is real.
8. `OrderServiceImpl.processOrder` takes the payment and saves the order (inferred, beyond the digest's depth).
9. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` saves the cart, probably with the order id (inferred).
10. `facade.OrderFacadeImpl.notify` sends emails in the background.
11. `order.OrderFacadeImpl.orderConfirmation` builds the response.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION` and lookup tables.
Writes: `ORDERS` and its child tables, `SM_TRANSACTION`, `CUSTOMER`, `CUSTOMER_ATTRIBUTE` and the three cart tables.
Outside calls: the store's payment provider (inferred) and mail.
On failure: `RestErrorHandler` returns a JSON error. No transaction around the whole checkout is visible, so check what remains saved.

Flow: Start a payment
Trigger: `POST /api/v1/cart/{code}/payment/init` -> `OrderPaymentApi.init`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart and refreshes its contents.
2. `PersistablePaymentPopulator.populate` turns the request into a payment object.
3. `PaymentServiceImpl.initTransaction` runs the payment, using the steps below.
4. `PaymentServiceImpl.getPaymentModulesConfigured` reads the store's payment settings.
5. `PaymentServiceImpl.getPaymentMethodByCode` finds the module that was asked for.
6. `PaymentModule.initTransaction` calls the provider. Seven implementations exist, including `Stripe3Payment`, `BraintreePayment` and `PayPalExpressCheckoutPayment`.
7. `SalesManagerEntityServiceImpl.save` stores the resulting transaction.
8. `ReadableTransactionPopulator.populate` builds the response, with a formatted amount.
Logged-in customers use `POST /api/v1/auth/cart/{code}/payment/init`. It follows the same steps, after looking up the customer with `CustomerServiceImpl.getByNick`.
Reads: `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Writes: `SM_TRANSACTION`, plus `SHOPPING_CART`, `SHOPPING_CART_ITEM` and `SHOPPING_CART_ATTR_ITEM`, because loading a cart may update it.
Outside calls: the payment provider chosen by the store. Money orders stay offline (inferred).
On failure: the provider is called before the save. If the save fails, the provider may hold a transaction that the database does not know (inferred).

Flow: Get a shipping quote
Trigger: `POST /api/v1/cart/{code}/shipping` -> `OrderShippingApi.shipping`
Steps:
1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` finds the destination country, from the cache when possible.
3. `facade.OrderFacadeImpl.getShippingQuote` prepares the request for a quote.
4. `ShoppingCartServiceImpl.createShippingProduct` lists the items that need shipping.
5. `ShippingServiceImpl.getShippingQuote` asks the configured shipping module for prices and stores the options (inferred, beyond the digest's depth).
6. `facade.OrderFacadeImpl.getShippingSummary` reduces the quote to what the shopper needs.
7. `ReadableShippingSummaryPopulator.populate` builds the response.
8. `LabelUtils.getMessage` adds translated labels.
The stored quote matters later: the total and checkout calls read it back through `ShippingQuoteServiceImpl.getShippingSummary`.
Reads: `COUNTRY`, `SHIPING_ORIGIN`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`. The missing letter in `SHIPING_ORIGIN` is real.
Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG` and the three cart tables. The GET version for logged-in customers writes the same tables.
Outside calls: UPS or USPS when the store uses `UPSShippingQuote` or `USPSShippingQuote`. Other modules calculate prices from rules or distance.
On failure: details probably go to `MERCHANT_LOG` (inferred). Exceptions become JSON errors in `RestErrorHandler`.

Flow: Add an item to a new cart
Trigger: `POST /api/v1/cart` -> `ShoppingCartApi.addToCart`
Steps:
1. `facade.ShoppingCartFacadeImpl.addToCart` receives the item, the store and the language.
2. `facade.ShoppingCartFacadeImpl.uniqueShoppingCartCode` creates the code that identifies the cart from now on.
3. `facade.ShoppingCartFacadeImpl.readableShoppingCart` finishes the work. The digest stops here, but its table list shows that the product is checked and the cart saved.
4. `ReadableShoppingCartMapper.convert` builds the response for the shopper (inferred for this call).
The caller must keep the returned code, because every later cart, shipping, payment and checkout call needs it. To change an existing cart, use `PUT /api/v1/cart/{code}`, handled by `ShoppingCartApi.modifyCart`. For several items at once, use `POST /api/v1/cart/{code}/multi`.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: none visible.
On failure: exceptions reach `RestErrorHandler`, which returns a 404 for `ResourceNotFoundException` and a 400 for other service errors. Anonymous carts have no owner check visible, so the code itself gives access (inferred).

Flow: Create a product
Trigger: `POST /api/v1/private/product` -> `ProductApi.create`
Steps:
1. `ProductCommonFacadeImpl.saveProduct` receives the product, the store and the language.
2. `SalesManagerEntityService.getById` loads an existing record when the request has an id (inferred).
3. `PersistableProductMapper.merge` copies the request into a `Product`, with its descriptions, stock, prices, images and categories.
4. `ProductServiceImpl.saveProduct` saves the product and everything attached to it.
5. `PublishProductAspect` publishes a product event after the save (inferred).
6. `IndexProductEventListener.productOfEvent` reloads the full product, so the search index can be updated.
The newer `POST /api/v2/private/product`, handled by `ProductApiV2.createV2`, does the same job for the version that supports variants. It may also write `PRODUCT_OPTION_VALUE`.
Reads: `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
Writes: `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_PRICE_DESCRIPTION`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_IMAGE_DESCRIPTION`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT`.
Outside calls: file storage for images and OpenSearch for indexing (both inferred).
On failure: `productOfEvent` throws a `RuntimeException` when the reload fails. Whether that also fails the save is not visible.

Flow: Register a customer
Trigger: `POST /api/v1/customer/register` -> `AuthenticateCustomerApi.register`
Steps:
1. `facade.CustomerFacadeImpl.checkIfUserExists` checks whether the username is taken. A username is unique within one store, not across all stores.
2. `facade.CustomerFacadeImpl.registerCustomer` creates the account, using the steps below.
3. `facade.CustomerFacadeImpl.userExist` repeats the username check.
4. `facade.CustomerFacadeImpl.getCustomerModel` builds the `Customer`, including the encoded password and default groups (inferred).
5. `CustomerServiceImpl.saveOrUpdate` saves the customer.
6. `AuthenticationManager.authenticate` logs the new customer in with the password just given.
7. `UserDetailsService.loadUserByUsername` loads the login details.
8. `JWTTokenUtil.generateToken` creates the token returned to the caller.
Later calls send that token. `GET /api/v1/auth/customer/refresh` replaces it before it expires.
Reads: `COUNTRY`, `ZONE`, `LANGUAGE`, `CUSTOMER_OPTION`, `SM_GROUP`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: none visible in this flow. The staff version, `CustomerApi.create`, also sends a welcome message through `facade.CustomerFacadeImpl.notifyNewCustomer`.
On failure: the customer is saved before login. If login fails, the account probably exists although the caller received an error (inferred).

Flow: Change an order's status
Trigger: `PUT /api/v1/private/orders/{id}/status` -> `OrderApi.updateOrderStatus`
Steps:
1. `AuthorizationUtils.authenticatedUser` finds the staff user, or throws `UnauthorizedException`.
2. `AuthorizationUtils.authorizeUser` checks the user's group. Anyone who is not a super administrator must also belong to the store.
3. `OrderServiceImpl.getOrder` loads the order for that store.
4. `facade.OrderFacadeImpl.updateOrderStatus` prepares a history entry, using the steps below.
5. `LabelUtils.getMessage` produces the translated comment.
6. `orderstatus.OrderStatusHistory.setCustomerNotified` is set to 0, so the entry says the customer was not told.
7. `OrderServiceImpl.addOrderStatusHistory` adds the entry and saves the order.
A similar call, `POST /api/v1/private/orders/{id}/history`, lets staff add their own history entry through `facade.OrderFacadeImpl.createOrderStatus`.
Reads: `USERS`, `MERCHANT_STORE`.
Writes: `ORDERS`, `ORDER_STATUS_HISTORY` and the other order tables, because saving an order also saves its children.
Outside calls: none visible, so no email is sent from this flow.
On failure: the facade calls `printStackTrace` on a `ServiceException`. The caller may therefore see success although nothing was saved (inferred).

Flow: Configure a payment method for a store
Trigger: `POST /api/v1/private/modules/payment` -> `PaymentApi.configure`
Steps:
1. `PaymentServiceImpl.getPaymentMethods` lists the payment modules available to the store.
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads what the store has already set up.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` saves the change, using the steps below.
4. `PaymentModule.validateModuleConfiguration` lets the chosen module check its own settings.
5. `MerchantConfigurationServiceImpl.getMerchantConfiguration` loads the store's payment settings row.
6. `EncryptionImpl.decrypt` decrypts the stored text.
7. `ConfigurationModulesLoader.loadIntegrationConfigurations` turns the JSON into one entry per module.
8. `ConfigurationModulesLoader.toJSONString` writes the updated list back to JSON.
9. `EncryptionImpl.encrypt` encrypts it again.
10. `MerchantConfigurationServiceImpl.saveOrUpdate` stores the row.
All payment methods of a store share one encrypted value, so a bad save affects every method. Shipping modules work the same way, through `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.
Reads: `MODULE_CONFIGURATION`.
Writes: `MERCHANT_CONFIGURATION`.
Outside calls: none visible.
On failure: unreadable JSON becomes a `ServiceException`. Changing the encryption key would make all saved settings unreadable (inferred).

=== risks ===
Risk: Capture, refund and authorize look empty
Where: `OrderPaymentApi.capturePayment`
Why: The digest shows no project calls here or in `OrderPaymentApi.refundPayment`, so staff may believe money moved when nothing happened.

Risk: Payment taken but order not saved
Where: `facade.OrderFacadeImpl.processOrder`
Why: No transaction around the whole checkout is visible, so a late error could leave a charged customer without an order (inferred).

Risk: Card details stored with orders
Where: `Order.creditCard`
Why: The order entity contains a credit card object; if full numbers are stored, security and compliance duties follow (contents not visible).

Risk: Deleting a category reaches its products
Where: `CategoryApi.delete`
Why: This call may write product, price, stock and review tables, so one delete could remove or change many products.

Risk: The error handler can itself fail
Where: `RestErrorHandler.handleServiceException`
Why: It requires every exception to have a cause, so an error without one raises a `NullPointerException` and hides the real message.

Risk: Delete endpoint outside the private URLs
Where: `ProductGroupApi.deleteGroup`
Why: `DELETE /api/v1/products/group/{code}` lacks `/private/`, so it may be open to anyone if security rules rely on the URL (inferred).

Risk: Failed status changes may look successful
Where: `facade.OrderFacadeImpl.updateOrderStatus`
Why: A service error is only printed to the console, so staff may think an order moved on when it did not (inferred).

Risk: Reading a cart can change it
Where: `ShoppingCartServiceImpl.getByCode`
Why: Cart, total and shipping GET calls may write cart tables, so retries, parallel calls or read-only databases can cause surprises.

Risk: Missing stock breaks product pages
Where: `ReadableProductPopulator.populate`
Why: It handles an empty quantity in one line, then uses it unchecked in another, so one incomplete product fails the whole response.

Risk: Two product APIs to keep in step
Where: `ProductApiV2.createV2`
Why: Versions 1 and 2 write the same product tables through different code, so a fix in one can be missed in the other.

=== risks.questions ===
- How do staff capture and refund payments today, given that `OrderPaymentApi.capturePayment` and `OrderPaymentApi.refundPayment` show no logic?
- What exactly is stored in `Order.creditCard`: full card numbers, masked numbers or nothing?
- Which database profile, file storage and mail sender does production use?
- Which clients still call the version 1 product endpoints, and is there a date to retire them?
- Is `DELETE /api/v1/products/group/{code}` protected, although it is not under `/private/`?
- Usernames are unique per store: how does `CustomerServiceImpl.getByNick` pick the right customer when two stores share one?
- What does "tiles" mean in class and constant names, and is that code still used?
- Where is the encryption key for `EncryptionImpl` kept, and has it ever been changed?

=== controllers ===
- AbstractController: shared base class for controllers (inferred from its name)
- AuthenticateCustomerApi: customer registration, login, token refresh and password change
- AuthenticateUserApi: staff login and token refresh
- CacheApi: clears the cached data of one store
- CatalogApi: manages catalogs and the categories listed in them
- CategoryApi: lists, creates, moves, hides and deletes product categories
- ConfigurationsApi: payment and shipping configuration endpoints that show no logic
- ContactApi: sends a shopper's contact message to the store by email
- ContentAdministrationApi: lists, uploads, renames and removes content images for staff
- ContentApi: pages, content boxes and uploaded files of a store
- CustomerApi: customer records, for staff and for customers themselves
- CustomerNewsletterApi: newsletter sign-up; its update and delete calls show no logic
- CustomerReviewApi: reviews written about customers
- DefaultController: returns the application version and build time
- FileUploadExceptionAdvice: handles file upload errors, such as files that are too large (inferred)
- FilesController: serves static files, and digital products to authorised staff
- ImagesController: serves store and product images, with a placeholder when missing
- MarketPlaceApi: marketplace details of a store, and store sign-up
- MerchantStoreApi: creates and manages stores, their logo, marketing and child stores
- ModulesApi: integration modules (inferred); no endpoints appear in the digest
- OptinApi: creates sign-up types such as a newsletter
- OrderApi: checkout, order lists and details, customer and status changes
- OrderPaymentApi: starts payments and lists transactions; capture and refund show no logic
- OrderShippingApi: calculates shipping options for a cart
- OrderStatusHistoryApi: lists and adds status history entries of an order
- OrderTotalApi: calculates a cart's total with shipping and tax
- PaymentApi: lists and configures a store's payment modules
- ProductApi: version 1 of product management and product lists
- ProductApiV2: version 2 of product management, with support for variants
- ProductAttributeOptionApi: manages options, option values and the attributes of products
- ProductGroupApi: manages named groups of products, such as featured items
- ProductImageApi: uploads, orders and deletes product images
- ProductInventoryApi: manages stock records of products
- ProductManufacturerApi: manages manufacturers, also called brands
- ProductPriceApi: manages prices attached to a product's stock records
- ProductPropertySetApi: manages sets of options offered for product types
- ProductRelationshipApi: lists products related to a product
- ProductReviewApi: lists, creates, updates and deletes product reviews
- ProductTypeApi: manages product types
- ProductVariantApi: manages the sellable variants of a product
- ProductVariantGroupApi: groups variants so that they share images
- ProductVariationApi: manages option and value pairs used to build variants
- PublicConfigsApi: returns the store settings that a storefront needs
- ReferencesApi: lists countries, zones, languages, currencies and measures
- ResetCustomerPasswordApi: lets customers reset a forgotten password
- ResetUserPasswordApi: lets staff reset a forgotten password
- RestErrorHandler: turns exceptions into JSON error responses
- SearchApi: product search and autocomplete
- SearchToolsApi: starts the rebuild of the search index (inferred from its URL)
- SecurityApi: lists staff groups and permissions
- ShippingConfigurationApi: configures shipping modules, origin address and package sizes
- ShippingExpeditionApi: sets where a store ships, and lists those countries
- ShopErrorController: handles the general error page
- ShoppingCartApi: creates, reads and changes shopping carts
- StoreContactRESTController: older public store details and contact endpoints
- SystemRESTController: registers integration modules and sign-up types for system use
- TaxClassApi: manages tax classes
- TaxRatesApi: manages tax rates by country and zone
- UserApi: manages staff users, their passwords and their status

=== entities ===
- AbstractUserConnection: base class for a link to an outside login account (inferred)
- AbstractUserConnectionWithCompositeKey: outside login link identified by a combined key
- AuditSection: creation and change details embedded in many records
- Billing: billing name and address stored inside a customer or order
- Catalog: a named selection of categories in a store
- CatalogCategoryEntry: places one category in one catalog
- Category: a node in a store's product category tree
- CategoryDescription: translated name, URL and search text of a category
- Content: a page or content box of a store
- ContentDescription: translated text and URL of a page or box
- Country: a country, with its zones
- CountryDescription: translated name of a country
- CredentialsReset: password reset request data stored with a customer or user
- CreditCard: card details embedded in an order
- Currency: a currency that stores can use
- Customer: a shopper of one store, with login and addresses
- CustomerAttribute: a customer's answer to a custom question
- CustomerOptin: one person's sign-up, for example to a newsletter
- CustomerOption: a custom question that a store asks its customers
- CustomerOptionDescription: translated text of a customer question
- CustomerOptionSet: links a customer question to a possible answer
- CustomerOptionValue: a possible answer to a customer question
- CustomerOptionValueDescription: translated text of a possible answer
- CustomerReview: a rating that one customer gives another
- CustomerReviewDescription: translated text of a customer review
- Delivery: delivery name and address stored inside other records
- DigitalProduct: the downloadable file that belongs to a product
- FileHistory: size, dates and download count of a store's file
- GeoZone: a group of countries
- GeoZoneDescription: translated name of a group of countries
- Group: a group of users with the same permissions
- IntegrationModule: an available payment or shipping module and its settings template
- Language: a language that stores can use
- Manufacturer: a brand or maker of products
- ManufacturerDescription: translated name and link of a manufacturer
- MerchantConfiguration: one setting of a store, stored as key and value
- MerchantLog: a log message about a store and module
- MerchantStore: a shop; almost all other data belongs to one
- Optin: a type of sign-up that a store offers
- Optionable: marks things that carry an option and value (inferred)
- Order: a completed purchase, with copied addresses and totals
- OrderAccount: recurring billing account linked to an order (inferred)
- OrderAccountProduct: one product billed through an order account
- OrderAttribute: an extra key and value stored with an order
- OrderProduct: one order line, with copied product name and SKU
- OrderProductAttribute: an option chosen for an order line, copied at purchase
- OrderProductDownload: a file the buyer can download, with limits
- OrderProductPrice: the price copied to an order line
- OrderStatusHistory: one status change of an order, with a comment
- OrderTotal: one line of an order's total, such as tax
- Permission: a single right that groups can have
- Product: an item that a store sells
- ProductAttribute: one option value attached to a product, with extra price
- ProductAvailability: stock of a product or variant, with its prices
- ProductDescription: translated name, text and URL of a product
- ProductDimensions: size and weight embedded in a stock record
- ProductImage: an image or video link of a product
- ProductImageDescription: translated alternative text of a product image
- ProductOption: a reusable choice, such as size or colour
- ProductOptionDescription: translated name of a product option
- ProductOptionSet: an option and its values, offered for product types
- ProductOptionValue: one value of an option, such as red
- ProductOptionValueDescription: translated name of an option value
- ProductPrice: a price of a stock record, with optional special price
- ProductPriceDescription: translated text shown with a price
- ProductRelationship: links related products, or puts products in a named group
- ProductReview: a customer's rating of a product
- ProductReviewDescription: translated text of a product review
- ProductType: a kind of product, such as general or service
- ProductTypeDescription: translated name of a product type
- ProductVariant: a sellable version of a product, with its own SKU
- ProductVariantGroup: variants of a product that share images
- ProductVariantImage: an image shared by a group of variants
- ProductVariantImageDescription: translated alternative text of a variant image
- ProductVariation: a reusable pair of one option and one value
- Quote: a shipping price offered for a cart or order
- RemoteUser: a user known from an outside login service (inferred)
- ShippingOrigin: the address a store ships from
- ShoppingCart: a shopper's open cart, found by its code
- ShoppingCartAttributeItem: an option chosen for a cart item
- ShoppingCartItem: one product and its quantity in a cart
- SystemConfiguration: one setting of the whole system
- SystemNotification: a dated message for a store or user
- TaxClass: a tax category given to products
- TaxRate: a tax percentage for a class and place
- TaxRateDescription: translated name of a tax rate
- Transaction: one payment step, such as authorize, capture or refund
- User: a staff member who manages a store
- UserConnection: a customer's link to an outside login account (inferred)
- UserConnectionPK: the combined key of an outside login link
- Zone: a state or province of a country
- ZoneDescription: translated name of a zone
