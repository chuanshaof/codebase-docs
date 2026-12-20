=== overview.one_line ===
A multi-store online shop backend: catalog, carts, checkout, payments, shipping, content, exposed as a REST API.

=== overview.what_it_does ===
It stores stores, products with options, variants, prices and stock, categories, customers, carts, orders, payments, tax rules and content pages. Shoppers browse, fill carts and check out through a public API. Store staff manage catalog, orders, users and settings through private API calls. It also serves product images and downloadable files, and sends emails.

=== overview.users ===
- Shopper (storefront app): browses products, manages a cart, registers, logs in, checks out, reads past orders.
- Store administrator: manages products, categories, prices, inventory, content, tax and shipping settings.
- Order staff: views orders, changes status, records history, lists payment transactions.
- Super administrator: creates and manages stores, child stores, users and permission groups.
- Merchant signing up: registers a new store through the marketplace signup endpoints.
- Storefront or browser: loads product images and static files from the `/static` URLs.

=== overview.called_by ===
Storefront web app, admin web app, browsers loading images and files.

=== overview.system ===
One Spring Boot web application with a REST API, backed by one relational database.

=== overview.uses ===
- Database: MySQL in most profiles, H2 for tests and the docker profile.
- Payments: Braintree, Stripe, PayPal, Beanstream and money order modules (`PaymentModule` implementations).
- Shipping: UPS, USPS, Canada Post, custom weight and distance rules (`ShippingQuoteModule` implementations).
- Mail: JavaMail via `DefaultEmailSenderImpl` or Amazon SES via `SESEmailSenderImpl`, FreeMarker templates.
- Files: local disk, Infinispan, Amazon S3 or Google Cloud Storage for images and content files.
- Search: OpenSearch through `SearchModule`, called by `SearchServiceImpl`.
- Rules: Drools rules loaded by `DroolsBeanFactory`.
- Geolocation: MaxMind GeoIP2 via `GeoLocationImpl`; Google Maps services library.

=== overview.features ===
- Multi-store and marketplace management
- Product catalog with options, variants and prices
- Categories, manufacturers and catalogs
- Shopping cart with promo codes
- Checkout, orders and order status history
- Payment and shipping module configuration
- Customer accounts, reviews and newsletter opt-ins
- Content pages, boxes and file storage

=== overview.terms ===
- salesmanager: root Java package (`com.salesmanager`) and the `SalesManagerEntity` base names; the code shows no sales-manager role (inferred: the product's old name).
- Readable / Persistable: `Readable*` classes are API output models; `Persistable*` classes are API input models for create and update. Neither is the JPA entity.
- populator / mapper: both convert between entities and API models; `ReadableProductPopulator` is the older style, the `Mapper` interface (`ReadableProductMapper`) the newer one.
- option / option value / attribute: `ProductOption` is a choice like size, `ProductOptionValue` its value, `ProductAttribute` attaches a value to one product.
- property: an attribute marked `attributeDisplayOnly`, shown read-only, not selectable (`ReadableProductPopulator.populate`).
- variation / variant: `ProductVariation` is an option-value combination; `ProductVariant` is a sellable SKU of a product built from variations (inferred).
- inventory / availability: the `inventory` endpoints write `PRODUCT_AVAILABILITY`; `ProductAvailability` holds quantity, order limits and prices per SKU.
- property set: `ProductPropertySetApi` manages `ProductOptionSet` rows in `PRODUCT_OPTION_SET`; the API name and entity name differ.

=== overview.modules ===
- shopizer: parent Maven build, Spring Boot 2.5 parent, shared versions.
- sm-core-model: JPA entities (`Product`, `Order`, `MerchantStore`) and the `SalesManagerEntity` base class.
- sm-core: business services, repositories, integration modules (payment, shipping, CMS, search, email).
- sm-core-modules: shared module contracts and constants for integrations.
- sm-shop-model: API input and output models (`Readable*`, `Persistable*`).
- sm-shop: the runnable app: REST controllers, facades, mappers, populators, security, configuration.
- `com.salesmanager.shop.store.api`: versioned REST controllers (`v1`, `v2`) and `RestErrorHandler`.
- `com.salesmanager.shop.store.facade` and `store.controller.*.facade`: facades between controllers and services.
- `com.salesmanager.core.business.services`: domain services built on `SalesManagerEntityServiceImpl`.
- `com.salesmanager.core.business.modules`: pluggable integrations for files, payment, shipping and search.

=== overview.start_files ===
- sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java: the application entry point.
- sm-shop/src/main/resources/application.properties: port, schema, actuator and logging settings.
- sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java: checkout, shipping and order logic meet here.
- sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java: base save, delete and lookup every service inherits.

=== architecture.summary ===
A layered Spring Boot app split into Maven modules. A request hits a REST controller in `sm-shop`, which calls a facade. The facade converts API models with mappers or populators and calls services in `sm-core`. Services use Spring Data repositories over JPA entities from `sm-core-model`, and pluggable modules for payment, shipping, files and search.

=== architecture.layers ===
Controllers live in `sm-shop` under `com.salesmanager.shop.store.api.v1` and `v2`, plus a few older ones like `FilesController`, `ImagesController` and `SystemRESTController`. Public paths start with `/api/v1`; admin paths contain `/private`; logged-in customer paths contain `/auth`.

Controllers receive the current `MerchantStore` and `Language` as hidden parameters (`@ApiIgnore`), so every call is scoped to one store (inferred: resolved from the `store` and `lang` request parameters).

Facades such as `facade.OrderFacadeImpl`, `facade.ShoppingCartFacadeImpl`, `CategoryFacadeImpl` and `ProductCommonFacadeImpl` hold most application logic. They check permissions, convert `Persistable*` input into entities and entities into `Readable*` output. Two facade generations coexist: `facade.CustomerFacadeImpl` and `customer.CustomerFacadeImpl`, `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`.

Services in `sm-core` (`OrderServiceImpl`, `ShoppingCartServiceImpl`, `PaymentServiceImpl`, `ShippingServiceImpl`) mostly extend `SalesManagerEntityServiceImpl`. That base class wraps a `JpaRepository`: `save` calls `saveAndFlush`, `delete` calls `repository.delete`.

Repositories such as `CustomerRepository` and `ShoppingCartRepository` use JPQL queries plus some custom `*RepositoryImpl` classes.

Integrations sit behind interfaces: `PaymentModule`, `ShippingQuoteModule`, `FileGet` and `SearchModule`. Their per-store settings are stored as encrypted JSON in `MERCHANT_CONFIGURATION`, read by `ConfigurationModulesLoader.loadIntegrationConfigurations`.

=== architecture.cross_cutting ===
- Security: JWT tokens from `JWTTokenUtil`; separate admin and customer providers (`JWTAdminAuthenticationProvider`, `JWTCustomerAuthenticationProvider`); passwords via Spring `PasswordEncoder`.
- Authorization: checked in code per endpoint through `AuthorizationUtils.authorizeUser` and `UserFacadeImpl.authorizedGroup`; `FilesController.downloadProduct` uses `@PreAuthorize`.
- Transactions: `@Transactional` on `ShoppingCartServiceImpl` methods; elsewhere each `SalesManagerEntityServiceImpl.save` flushes immediately.
- Error handling: `RestErrorHandler` maps exception types to HTTP status and an `ErrorEntity`; `ShopErrorController` handles `/error`.
- Caching: `CacheUtils` wraps a Spring `Cache`; `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`; `CacheApi.clearCache` evicts per store.
- Events: `ProductImageServiceImpl` and `PublishProductAspect` publish product events; `IndexProductEventListener` refreshes the product for search indexing.
- Async: `facade.OrderFacadeImpl.notify`, `EmailTemplatesUtils.sendContactEmail` and `customer.CustomerFacadeImpl.resetPasswordRequest` run with `@Async`.
- Secrets: payment and shipping module settings are encrypted with `EncryptionImpl` before saving.

=== architecture.feature_map ===
- Stores and marketplace: `MerchantStoreApi`, `MarketPlaceApi`, `StoreFacadeImpl`, `MerchantStoreServiceImpl`, `MerchantStore`.
- Products v1: `ProductApi`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`.
- Products v2 and variants: `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`.
- Options and attributes: `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOption`, `ProductAttribute`.
- Inventory and prices: `ProductInventoryApi`, `ProductPriceApi`, `ProductInventoryFacadeImpl`, `ProductAvailability`, `ProductPrice`.
- Categories and catalogs: `CategoryApi`, `CatalogApi`, `CategoryFacadeImpl`, `CatalogFacadeImpl`, `Category`, `Catalog`.
- Shopping cart: `ShoppingCartApi`, `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`.
- Checkout and orders: `OrderApi`, `facade.OrderFacadeImpl`, `OrderServiceImpl`, `Order`.
- Payments: `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `Transaction`.
- Shipping: `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingServiceImpl`, `ShippingQuoteServiceImpl`, `Quote`.
- Customers: `CustomerApi`, `AuthenticateCustomerApi`, `facade.CustomerFacadeImpl`, `CustomerServiceImpl`, `Customer`.
- Admin users and security: `UserApi`, `AuthenticateUserApi`, `SecurityApi`, `UserFacadeImpl`, `User`, `Group`.
- Content and files: `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`.
- Tax: `TaxClassApi`, `TaxRatesApi`, `TaxClass`, `TaxRate`.
- Search: `SearchApi`, `SearchToolsApi`, `SearchServiceImpl`.

=== architecture.exceptions ===
- `FilesController`, `ImagesController`, `SystemRESTController` and `StoreContactRESTController` sit outside the versioned `store.api` packages.
- `FilesController.downloadProduct` uses `@PreAuthorize`; most other endpoints check roles in code through `AuthorizationUtils`.
- `MerchantStoreApi.validateUserPermission` does its own store check, with a TODO saying Spring Security should be used.
- Two facade generations exist for customers and orders (`facade.*` and `customer.*` / `order.*` packages).
- Converters are split between older populators (`ReadableProductPopulator`) and newer `Mapper` classes (`ReadableProductMapper`).
- `ShoppingCartServiceImpl` uses `@Transactional`; most other services rely on per-save flushing.
- `ProductImageApi.deleteImage` and `ProductApi.changeProductOrder` call the generic `SalesManagerEntityService` directly, skipping a facade.
- `SearchToolsApi.contact` is the method name for the search re-index endpoint.

=== flows ===
Flow: Checkout a cart
Trigger: `POST /api/v1/auth/cart/{code}/checkout` -> `OrderApi.checkout`
Steps:
1. `CustomerServiceImpl.getByNick` loads the logged-in customer.
2. `ShoppingCartServiceImpl.getByCode` loads the cart.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` and `OrderServiceImpl.caculateOrderTotal` compute shipping and totals.
5. `OrderServiceImpl.processOrder` saves the order and payment transaction.
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart.
7. `facade.OrderFacadeImpl.notify` sends the confirmation asynchronously.
8. `order.OrderFacadeImpl.orderConfirmation` builds the response.
Reads: `COUNTRY`, `CURRENCY`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`.
Writes: `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART`, `CUSTOMER`.
Outside calls: payment provider through a `PaymentModule` (inferred from `PaymentServiceImpl.processPayment`); email.
On failure: exceptions reach `RestErrorHandler`; the digest stops at depth limit, so rollback behaviour is not visible.
The anonymous variant `POST /api/v1/cart/{code}/checkout` first creates the customer through `facade.CustomerFacadeImpl.populateCustomerModel`.

Flow: Add to or change a cart
Trigger: `POST /api/v1/cart` -> `ShoppingCartApi.addToCart`; `PUT /api/v1/cart/{code}` -> `ShoppingCartApi.modifyCart`
Steps:
1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode` and adds the item.
2. `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `getCartModel` and changes items.
3. Promo codes go through `POST /api/v1/cart/{code}/promo/{promo}`, saved by `SalesManagerEntityServiceImpl.save`.
4. `ReadableShoppingCartMapper.convert` builds the response.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: none shown.
On failure: errors map through `RestErrorHandler`. Note that reading a cart (`GET /api/v1/cart/{code}`) also writes cart tables.

Flow: Start a payment
Trigger: `POST /api/v1/auth/cart/{code}/payment/init` -> `OrderPaymentApi.init`
Steps:
1. `CustomerServiceImpl.getByNick` and `ShoppingCartServiceImpl.getByCode` load customer and cart.
2. `PersistablePaymentPopulator.populate` builds the payment.
3. `PaymentServiceImpl.initTransaction` reads configured modules with `getPaymentModulesConfigured`.
4. The chosen `PaymentModule.initTransaction` runs, for example `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` formats the response.
Reads: `CUSTOMER`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Writes: `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: the payment provider API of the selected module.
On failure: provider errors surface as exceptions to `RestErrorHandler` (inferred).

Flow: Get a shipping quote
Trigger: `POST /api/v1/cart/{code}/shipping` -> `OrderShippingApi.shipping`
Steps:
1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` resolves the delivery country (cached).
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the result.
Reads: `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`.
Outside calls: carrier APIs through `ShippingQuoteModule` (`UPSShippingQuote`, `USPSShippingQuote`).
On failure: carrier problems are logged to `MERCHANT_LOG` (inferred from the write list).

Flow: Create or update a product
Trigger: `POST /api/v1/private/product` -> `ProductApi.create`
Steps:
1. `ProductCommonFacadeImpl.saveProduct` loads an existing product by id when given.
2. `PersistableProductMapper.merge` copies input into the `Product` entity.
3. `ProductServiceImpl.saveProduct` saves product and children.
4. Product events trigger `IndexProductEventListener` for search indexing (inferred from `PublishProductAspect`).
Reads: `CATEGORY`, `MANUFACTURER`, `PRODUCT_TYPE`, `LANGUAGE`.
Writes: `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_VARIANT`, `PRODUCT_RELATIONSHIP`.
Outside calls: search index through `SearchServiceImpl` (inferred).
On failure: errors go to `RestErrorHandler`. The v2 path `POST /api/v2/private/product` -> `ProductApiV2.createV2` writes the same tables plus option values.

Flow: Register and log in a customer
Trigger: `POST /api/v1/customer/register` -> `AuthenticateCustomerApi.register`
Steps:
1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects duplicate user names in the store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the model and calls `CustomerServiceImpl.saveOrUpdate`.
3. `AuthenticationManager.authenticate` logs the new customer in.
4. `JWTTokenUtil.generateToken` returns a JWT.
Reads: `COUNTRY`, `ZONE`, `LANGUAGE`, `CUSTOMER_OPTION`, `SM_GROUP`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: none shown.
On failure: authentication errors map through `RestErrorHandler`. Login alone is `POST /api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`.

Flow: Change order status
Trigger: `PUT /api/v1/private/orders/{id}/status` -> `OrderApi.updateOrderStatus`
Steps:
1. `AuthorizationUtils.authenticatedUser` and `AuthorizationUtils.authorizeUser` check the admin and store.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` entry.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.
Reads: `MERCHANT_STORE`, `USERS`.
Writes: `ORDERS`, `ORDER_STATUS_HISTORY`, `ORDER_TOTAL`, `ORDER_PRODUCT`.
Outside calls: none shown.
On failure: `updateOrderStatus` catches `ServiceException` and only prints the stack trace, so the caller may see success.

Flow: Configure a payment module
Trigger: `POST /api/v1/private/modules/payment` -> `PaymentApi.configure`
Steps:
1. `PaymentServiceImpl.getPaymentMethods` lists available modules from `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.savePaymentModuleConfiguration` validates with `PaymentModule.validateModuleConfiguration`.
3. It reads the current settings with `MerchantConfigurationServiceImpl.getMerchantConfiguration` and `EncryptionImpl.decrypt`.
4. `ConfigurationModulesLoader.toJSONString` and `EncryptionImpl.encrypt` serialize and encrypt.
5. `MerchantConfigurationServiceImpl.saveOrUpdate` stores it.
Reads: `MODULE_CONFIGURATION`.
Writes: `MERCHANT_CONFIGURATION`.
Outside calls: none.
On failure: validation errors become exceptions. The shipping equivalent is `ShippingConfigurationApi.configure`.

=== risks ===
Risk: Generic error handler can itself fail
Where: `RestErrorHandler.handleServiceException(Exception)`
Why: It calls `Objects.requireNonNull(exception.getCause())`; any exception without a cause throws inside the handler. The `ServiceRuntimeException` handler also dereferences a possibly null cause.

Risk: Deleting a category deletes products
Where: `CategoryApi.delete`
Why: The data access lists writes to `PRODUCT` and all product child tables. One admin call may remove many products.

Risk: Order status failures are swallowed
Where: `facade.OrderFacadeImpl.updateOrderStatus`
Why: It calls `ServiceException.printStackTrace` instead of rethrowing, so the API may report success when nothing was saved.

Risk: Payment capture, refund and authorize show no logic
Where: `OrderPaymentApi.capturePayment`, `OrderPaymentApi.refundPayment`, `OrderPaymentApi.authorizePayment`
Why: The digest shows no project calls from them. They may be stubs, or calls the analysis missed; money flows depend on them.

Risk: Read endpoints write data
Where: `ShoppingCartApi.getByCode`, `OrderTotalApi.calculateTotal`, `OrderShippingApi.shipping`
Why: GET calls write cart tables, and `ShoppingCartServiceImpl.getByCode` can call `SalesManagerEntityServiceImpl.delete`. Retries and caches may change carts unexpectedly.

Risk: Authorization is coded per endpoint
Where: `AuthorizationUtils.authorizeUser`, `MerchantStoreApi.validateUserPermission`
Why: Each controller must remember the check. Some private flows, such as `ProductApi.create`, show no check in the digest (inferred; may be in security config).

Risk: Integration options silently dropped
Where: `ConfigurationModulesLoader.loadIntegrationConfigurations`
Why: It reads `integrationOptions` only when `integrationKeys` is non-null, a copy-paste check. Module options may vanish when keys are absent.

Risk: Product conversion breaks on partial data
Where: `ReadableProductPopulator.populate`
Why: `availability.getProductQuantity().intValue()` and `getManufacturer().getDescriptions().iterator().next()` throw on missing data. Everything is wrapped as `ConversionException`, hiding the cause.

Risk: Image storage failures are hidden
Where: `ImagesController.printImage`
Why: It logs `ServiceException` and returns a placeholder image. Broken S3 or GCP storage looks like missing images.

Risk: Misleading endpoint mapping
Where: `ContentApi.addFolder`
Why: It is mapped as `DELETE /api/v1/content/folder`, returns 201 and has an empty body. Clients calling it get success with no effect.

=== risks.questions ===
- Are `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` implemented, and which payment modules run in production?
- Which file storage backend is active: local, Infinispan, S3 or GCP, and where is it configured?
- Where is the key for `EncryptionImpl` kept, and how is it rotated?
- Is deleting a category meant to delete its products through `CategoryApi.delete`?
- Which facade generation is current: `facade.CustomerFacadeImpl` or `customer.CustomerFacadeImpl`, `facade.OrderFacadeImpl` or `order.OrderFacadeImpl`?
- Are v1 product endpoints (`ProductApi`) still used, or only v2 (`ProductApiV2`)?
- Which endpoints rely on Spring Security config instead of `AuthorizationUtils` for admin checks?
- What does "tiles" mean in class names, and is that code still used?

=== controllers ===
- AbstractController: shared base for older web controllers (inferred from its name).
- AuthenticateCustomerApi: customer login, registration, token refresh and password change.
- AuthenticateUserApi: admin user login and JWT token refresh.
- CacheApi: clears cached entries for one store.
- CatalogApi: manages catalogs and their category entries.
- CategoryApi: lists, creates, updates, moves and deletes categories.
- ConfigurationsApi: lists and creates payment and shipping configurations; digest shows no logic behind them.
- ContactApi: sends the storefront contact form email.
- ContentAdministrationApi: browses, uploads, renames, removes and downloads content files and images.
- ContentApi: manages content pages, boxes and uploaded files.
- CustomerApi: admin and self-service customer create, read, update, delete and addresses.
- CustomerNewsletterApi: subscribes and unsubscribes emails to the newsletter.
- CustomerReviewApi: creates, updates, deletes and lists reviews about customers.
- DefaultController: returns application version and build timestamp at `/`.
- FileUploadExceptionAdvice: handles file upload errors such as size limits (inferred from its name).
- FilesController: serves static files and protected digital product downloads.
- ImagesController: serves product, logo and content images, with a placeholder fallback.
- MarketPlaceApi: marketplace info, store signup and signup verification.
- MerchantStoreApi: creates and manages stores, child stores, branding and logo.
- ModulesApi: lists integration modules (inferred from its name; no entry points shown).
- OptinApi: creates opt-in definitions such as newsletters.
- OrderApi: checkout, order lists and details, customer and status changes.
- OrderPaymentApi: payment init, capturable orders, transactions, capture and refund.
- OrderShippingApi: shipping quotes for a cart.
- OrderStatusHistoryApi: reads and adds order status history entries.
- OrderTotalApi: calculates cart and order totals.
- PaymentApi: lists and configures payment modules for a store.
- ProductApi: v1 product create, update, delete, list and category links.
- ProductApiV2: v2 product create, read, update, delete and listing.
- ProductAttributeOptionApi: manages product options, option values and product attributes.
- ProductGroupApi: manages product groups and product membership in them.
- ProductImageApi: uploads, updates, lists and deletes product images.
- ProductInventoryApi: manages product inventory (availability) records.
- ProductManufacturerApi: manages manufacturers and lists them by store or category.
- ProductPriceApi: manages prices per product or inventory record.
- ProductPropertySetApi: manages property sets, stored as product option sets.
- ProductRelationshipApi: lists related products.
- ProductReviewApi: creates, updates, deletes and lists product reviews.
- ProductTypeApi: manages product types.
- ProductVariantApi: manages variants (SKUs) of a product.
- ProductVariantGroupApi: manages variant groups and their images.
- ProductVariationApi: manages variations and calculates a variant from choices.
- PublicConfigsApi: returns public store configuration flags.
- ReferencesApi: lists countries, zones, currencies, languages and measures.
- ResetCustomerPasswordApi: customer password reset request, verification and change.
- ResetUserPasswordApi: admin user password reset request, verification and change.
- RestErrorHandler: maps exceptions to HTTP status codes and JSON error bodies.
- SearchApi: product search and autocomplete.
- SearchToolsApi: triggers search re-indexing.
- SecurityApi: lists permission groups and permissions.
- ShippingConfigurationApi: shipping modules, origin and package configuration.
- ShippingExpeditionApi: shipping expedition settings and ship-to countries.
- ShopErrorController: catch-all handler for `/error`.
- ShoppingCartApi: creates, reads, modifies carts and removes cart items.
- StoreContactRESTController: older public store info and contact endpoint.
- SystemRESTController: system endpoints for integration modules and opt-ins.
- TaxClassApi: manages tax classes.
- TaxRatesApi: manages tax rates by country and zone.
- UserApi: manages admin users, passwords and enabled status.

=== entities ===
- AbstractUserConnection: base for social login connections (inferred).
- AbstractUserConnectionWithCompositeKey: social login connection keyed by a composite key, table `USERCONNECTION`.
- AuditSection: embedded created and modified dates and user.
- Billing: embedded billing address of a customer or order.
- Catalog: named grouping of categories for a store.
- CatalogCategoryEntry: one category placed in a catalog.
- Category: product category in a tree, per store.
- CategoryDescription: category name and texts per language.
- Content: content page, box or other CMS item.
- ContentDescription: content texts per language.
- Country: country reference data.
- CountryDescription: country name per language.
- CredentialsReset: password reset token and expiry for a customer.
- CreditCard: embedded card details on an order.
- Currency: currency reference data.
- Customer: shopper account in one store, with addresses and groups.
- CustomerAttribute: value of a custom customer option for one customer.
- CustomerOptin: one email subscribed to an opt-in.
- CustomerOption: custom field definition for customers.
- CustomerOptionDescription: customer option name per language.
- CustomerOptionSet: links customer options to option values.
- CustomerOptionValue: allowed value of a customer option.
- CustomerOptionValueDescription: customer option value name per language.
- CustomerReview: review written about a customer.
- CustomerReviewDescription: review text per language.
- Delivery: embedded delivery address.
- DigitalProduct: downloadable file attached to a product.
- FileHistory: record of file downloads or storage (inferred).
- GeoZone: geographic zone grouping (inferred).
- GeoZoneDescription: geo zone name per language.
- Group: permission group of users or customers.
- IntegrationModule: available payment or shipping module definition.
- Language: supported language.
- Manufacturer: product brand or manufacturer.
- ManufacturerDescription: manufacturer name per language.
- MerchantConfiguration: per-store key-value setting, including encrypted module settings.
- MerchantLog: per-store log message, such as integration errors.
- MerchantStore: a store, with optional parent store, languages and currency.
- Optin: opt-in definition such as a newsletter.
- Optionable: shared contract for option-bearing items (inferred).
- Order: a placed order with totals, addresses and status.
- OrderAccount: recurring billing account for an order (inferred).
- OrderAccountProduct: product line inside an order account (inferred).
- OrderAttribute: extra key-value data on an order.
- OrderProduct: one product line in an order.
- OrderProductAttribute: chosen option on an order line.
- OrderProductDownload: download right for a digital product in an order.
- OrderProductPrice: price applied to an order line.
- OrderStatusHistory: status change entry on an order.
- OrderTotal: one total line of an order, such as tax or shipping.
- Permission: named permission granted to groups.
- Product: catalog product with dimensions, flags, categories and SKU.
- ProductAttribute: option value attached to a product, with price.
- ProductAvailability: inventory record: quantity, order limits and prices per SKU.
- ProductDescription: product name and texts per language.
- ProductDimensions: embedded length, width, height and weight.
- ProductImage: product image or video link.
- ProductImageDescription: image text per language.
- ProductOption: option definition such as size or color.
- ProductOptionDescription: option name per language.
- ProductOptionSet: property set grouping options and values for product types.
- ProductOptionValue: value of a product option.
- ProductOptionValueDescription: option value name per language.
- ProductPrice: price of a product availability record.
- ProductPriceDescription: price label and appender per language.
- ProductRelationship: link between products, also used for product groups.
- ProductReview: review of a product by a customer.
- ProductReviewDescription: product review text per language.
- ProductType: product type classification.
- ProductTypeDescription: product type name per language.
- ProductVariant: sellable SKU variant of a product.
- ProductVariantGroup: group of variants sharing images.
- ProductVariantImage: image of a variant group.
- ProductVariantImageDescription: variant image text per language.
- ProductVariation: option and value combination used to build variants.
- Quote: stored shipping quote for an order, table `SHIPPING_QUOTE`.
- RemoteUser: user authenticated by a remote system (inferred).
- ShippingOrigin: store address shipments leave from.
- ShoppingCart: a cart, identified by code, optionally linked to a customer.
- ShoppingCartAttributeItem: chosen option on a cart item.
- ShoppingCartItem: one product line in a cart.
- SystemConfiguration: global key-value system setting.
- SystemNotification: global system notification message.
- TaxClass: tax category assigned to products.
- TaxRate: tax rate for a country or zone and tax class.
- TaxRateDescription: tax rate name per language.
- Transaction: payment transaction on an order: type, amount, details.
- User: admin user of one store, with groups.
- UserConnection: social login connection, table `UserConnection`.
- UserConnectionPK: composite key of a user connection.
- Zone: state or province within a country.
- ZoneDescription: zone name per language.
