=== overview.one_line ===
An open-source e-commerce backend: stores, catalog, carts, orders and payments behind a REST API.

=== overview.what_it_does ===
It stores merchant stores, a product catalog with prices, stock and variants, customers, carts, orders and payment transactions. Shoppers browse, fill carts and check out through public endpoints. Store staff manage catalog, content, orders, tax, shipping and payment settings through private endpoints. It also serves product images and files, sends emails and indexes products for search.

=== overview.users ===
- Shopper (anonymous or logged-in customer): browses products, manages a cart, checks out, views own orders.
- Store administrator: manages products, categories, prices, stock, content pages and store settings.
- Order and payment staff: lists orders, changes order status, captures or refunds payments.
- Superadmin: manages several stores, users, groups and permissions across stores.
- Storefront or admin front end (inferred): calls the REST API and loads static images and files.

=== overview.called_by ===
Storefront and admin front ends (inferred), browsers loading images and files, Spring startup events.

=== overview.system ===
One Spring Boot web application exposing a REST API, built from five Maven modules.

=== overview.uses ===
- Database: MySQL in most profiles, H2 for tests and the docker profile, through JPA.
- Payments: Stripe, Braintree, PayPal, Beanstream and money order modules (`PaymentModule` implementations).
- Shipping quotes: UPS, USPS, Canada Post, custom weight and distance rules (`ShippingQuoteModule` implementations).
- Mail: JavaMail or AWS SES, with FreeMarker templates (`DefaultEmailSenderImpl`, `SESEmailSenderImpl`).
- Files: AWS S3, Google Cloud Storage, Infinispan or local disk for images and files.
- Search: OpenSearch through `SearchModule`, called from `SearchServiceImpl`.
- Rules: Drools via `DroolsBeanFactory` (inferred: used for shipping or pricing rules).
- Geolocation: MaxMind GeoIP2 in `GeoLocationImpl`; Google Maps services in the dependencies.

=== overview.features ===
- Multi-store catalog with categories, manufacturers and product types
- Product options, attributes, variants and variant groups
- Prices and stock per product or variant
- Shopping cart with promo codes
- Checkout with shipping quotes, tax and order totals
- Payment init, authorize, capture and refund
- Customer accounts, reviews, newsletter opt-in and password reset
- CMS content pages, boxes and file uploads

=== overview.terms ===
- Readable / Persistable: prefixes for API objects; Readable is returned to callers, Persistable is accepted as input.
- Populator / Mapper: two generations of converters between entities and API objects; both are still in use.
- Merchant / store: the same thing, a `MerchantStore`; stores can have parent and child stores.
- Availability / inventory: `ProductAvailability` holds stock and prices; the API calls it inventory.
- Variant / variation: a `ProductVariant` is a sellable SKU; a `ProductVariation` is an option-value combination defining it.
- Nick: the customer's login name (`CustomerRepository.findByNick`).
- Optin: a newsletter or marketing consent (`Optin`, `CustomerOptin`).
- Salesmanager: the root package name `com.salesmanager`; unclear from the code why, ask the team.

=== overview.modules ===
- sm-core-model: JPA entities, shared across the core and the shop layers.
- sm-core: services, repositories, payment and shipping modules, file storage managers, email and search integration.
- sm-core-modules: extension module interfaces and constants for integrations (inferred from name).
- sm-shop-model: API request and response objects (Readable and Persistable classes).
- sm-shop: the Spring Boot application, REST controllers, facades, mappers, populators and security.

=== overview.start_files ===
- sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java: the entry point that starts Spring Boot.
- sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java: checkout, shipping quotes and order handling.
- sm-core/src/main/java/com/salesmanager/core/business/services/common/generic/SalesManagerEntityServiceImpl.java: base service every entity service extends.
- sm-shop/src/main/java/com/salesmanager/shop/store/api/exception/RestErrorHandler.java: how exceptions become HTTP error responses.

=== architecture.summary ===
A request reaches a REST controller in `sm-shop`, which resolves the store and language, then calls a facade. The facade converts API objects with mappers or populators and calls core services in `sm-core`. Services use Spring Data repositories over the entities in `sm-core-model`. External systems sit behind module interfaces such as `PaymentModule`, `ShippingQuoteModule` and `FileGet`.

=== architecture.layers ===
- Controllers: `*Api` classes under `com.salesmanager.shop.store.api` in `sm-shop`; resolve store and language, then delegate to one facade. Keep business logic out of them.
- Facades: `*FacadeImpl` in `sm-shop`; turn API objects into entities and back. Two `CustomerFacade`, `OrderFacade` and `ShoppingCartFacade` versions exist; check the package.
- Converters: mappers (`Mapper.convert`, `Mapper.merge`) and older populators (`populate`); new code tends to use mappers (inferred).
- Services: `*ServiceImpl` in `sm-core`, most extending `SalesManagerEntityServiceImpl`; its `save` calls `saveAndFlush`, so every save hits the database immediately.
- Repositories: Spring Data interfaces in `sm-core`, plus `*RepositoryImpl` and `Pageable*Repository` classes for custom and paged queries.
- Integration modules: payment, shipping and file storage implementations in `sm-core`; the active one is chosen from encrypted merchant configuration.
- Entities: JPA classes in `sm-core-model` extending `SalesManagerEntity`; many have a separate `*Description` entity per language.

=== architecture.cross_cutting ===
- Security: JWT tokens from `JWTTokenUtil`, checked by `JWTAdminAuthenticationProvider` and `JWTCustomerAuthenticationProvider`; staff checks use `AuthorizationUtils.authorizeUser` and `UserFacadeImpl.authorizedGroup`.
- Store scoping: `AuthorizationUtils.authorizeUser` lets superadmins through and checks `UserFacadeImpl.authorizedStore` for everyone else.
- Error handling: `RestErrorHandler` maps `ServiceRuntimeException`, `ResourceNotFoundException`, `UnauthorizedException` and others to JSON `ErrorEntity` with HTTP status.
- Transactions: `@Transactional` appears on `ShoppingCartServiceImpl` methods; most other services rely on `saveAndFlush` per call (inferred from the digest).
- Caching: `CacheUtils` wraps a Spring `Cache`; `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode` are `@Cacheable`; `CacheApi.clearCache` evicts a store.
- Events: `ProductImageServiceImpl` and `PublishProductAspect` publish product events; `IndexProductEventListener` refreshes the search index.
- Async: emails run `@Async`, for example `EmailTemplatesUtils.sendContactEmail` and `facade.OrderFacadeImpl.notify`.
- Secrets: module settings are encrypted with `EncryptionImpl.encrypt` before `MerchantConfigurationServiceImpl.saveOrUpdate` stores them.

=== architecture.feature_map ===
- Catalog and products: `ProductApi`, `ProductApiV2`, `ProductCommonFacadeImpl`, `ProductServiceImpl`, `Product`.
- Options and attributes: `ProductAttributeOptionApi`, `ProductOptionFacadeImpl`, `ProductOptionServiceImpl`, `ProductAttribute`.
- Variants: `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi`, `ProductVariant`, `ProductVariation`.
- Stock and prices: `ProductInventoryApi`, `ProductPriceApi`, `ProductInventoryFacadeImpl`, `ProductAvailability`, `ProductPrice`.
- Categories: `CategoryApi`, `CategoryFacadeImpl`, `CategoryServiceImpl`, `Category`.
- Cart: `ShoppingCartApi`, `facade.ShoppingCartFacadeImpl`, `ShoppingCartServiceImpl`, `ShoppingCart`.
- Checkout and orders: `OrderApi`, `facade.OrderFacadeImpl`, `OrderServiceImpl`, `Order`.
- Payments: `OrderPaymentApi`, `PaymentApi`, `PaymentServiceImpl`, `Transaction`.
- Shipping: `OrderShippingApi`, `ShippingConfigurationApi`, `ShippingServiceImpl`, `Quote`.
- Customers: `CustomerApi`, `AuthenticateCustomerApi`, `facade.CustomerFacadeImpl`, `CustomerServiceImpl`, `Customer`.
- Staff users and security: `UserApi`, `AuthenticateUserApi`, `SecurityApi`, `UserFacadeImpl`, `User`.
- Stores: `MerchantStoreApi`, `StoreFacadeImpl`, `MerchantStoreServiceImpl`, `MerchantStore`.
- Content: `ContentApi`, `ContentAdministrationApi`, `ContentFacadeImpl`, `ContentServiceImpl`, `Content`.
- Tax: `TaxClassApi`, `TaxRatesApi`, `TaxClass`, `TaxRate`.
- Search: `SearchApi`, `SearchToolsApi`, `SearchServiceImpl`.

=== architecture.exceptions ===
- `ShoppingCartServiceImpl.getByCode` calls `SalesManagerEntityServiceImpl.delete`, so reading a cart can delete data.
- `OrderShippingApi.shipping` is a GET that writes `SHIPPING_QUOTE` and `MERCHANT_LOG`.
- `ProductImageApi`, `ProductApi.addProductToCategory` and `ProductManufacturerApi.delete` call services directly from the controller, skipping a facade.
- `MerchantStoreApi.validateUserPermission` does its own store check; its comment says Spring Security should be used.
- `CategoryApi` checks groups with `UserFacadeImpl.authorizedGroup`, while `ProductApi.create` shows no such call in its flow.
- `ContentApi.addFolder` is mapped as DELETE and has an empty body.
- `FilesController` and `ImagesController` serve bytes outside the `/api` tree and return placeholders instead of errors.
- `SystemRESTController` and `StoreContactRESTController` use an older `/services` URL style.

=== flows ===
Flow: Checkout of a cart
Trigger: POST /api/v1/auth/cart/{code}/checkout -> `OrderApi.checkout`
Steps:
1. `CustomerServiceImpl.getByNick` loads the logged-in customer.
2. `ShoppingCartServiceImpl.getByCode` loads the cart by code.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` and `OrderServiceImpl.caculateOrderTotal` compute shipping and totals.
5. `PersistablePaymentPopulator.populate` reads the payment; `OrderServiceImpl.processOrder` saves the order and payment.
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `facade.OrderFacadeImpl.notify` sends email asynchronously.
7. `order.OrderFacadeImpl.orderConfirmation` builds the confirmation response.
Reads: `COUNTRY`, `CURRENCY`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`, `ZONE`.
Writes: `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `CUSTOMER`.
Outside calls: the payment provider through a `PaymentModule` implementation (inferred, below the depth limit); email.
On failure: exceptions reach `RestErrorHandler`. Whether a failed payment rolls back the order is not visible; `processOrder` was cut at the depth limit.

Flow: Guest checkout
Trigger: POST /api/v1/cart/{code}/checkout -> `OrderApi.checkout`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the supplied password.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds and saves the customer via `CustomerServiceImpl.saveOrUpdate`.
4. `facade.CustomerFacadeImpl.checkIfUserExists` checks the user name in the store.
5. `facade.OrderFacadeImpl.processOrder` runs the same order path as the logged-in checkout.
6. `order.OrderFacadeImpl.orderConfirmation` returns the confirmation.
Reads: same as the logged-in checkout, plus `CUSTOMER_OPTION`, `LANGUAGE`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, `ORDERS` and order child tables, `SM_TRANSACTION`, cart tables.
Outside calls: payment provider (inferred) and email.
On failure: the customer is saved before the order. A later failure may leave a customer without an order (inferred).

Flow: Add to and change a cart
Trigger: POST /api/v1/cart -> `ShoppingCartApi.addToCart`; PUT /api/v1/cart/{code} -> `ShoppingCartApi.modifyCart`
Steps:
1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `uniqueShoppingCartCode`.
2. The item is resolved against the product, its attributes and variant.
3. `facade.ShoppingCartFacadeImpl.readableShoppingCart` returns the cart with prices.
4. For changes, `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `getCartModel` and updates items.
5. A promo code goes through POST /api/v1/cart/{code}/promo/{promo}, saved with `SalesManagerEntityServiceImpl.save`.
Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
Outside calls: none shown.
On failure: errors become JSON through `RestErrorHandler`. The cart code is the only key, so anyone with it can change the cart (inferred).

Flow: Shipping quote for a cart
Trigger: POST /api/v1/cart/{code}/shipping -> `OrderShippingApi.shipping`
Steps:
1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` resolves the delivery country, cached.
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules for options.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the result.
Reads: `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG`, cart tables.
Outside calls: carrier APIs through `ShippingQuoteModule` implementations such as `UPSShippingQuote` and `USPSShippingQuote`.
On failure: messages come from `LabelUtils.getMessage`. Module errors are probably logged to `MERCHANT_LOG` (inferred from its writes).

Flow: Payment initialisation
Trigger: POST /api/v1/cart/{code}/payment/init -> `OrderPaymentApi.init`
Steps:
1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `PersistablePaymentPopulator.populate` builds the payment from the request.
3. `PaymentServiceImpl.initTransaction` finds configured modules with `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the selected provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` returns it with a display amount.
Reads: `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Writes: `SM_TRANSACTION`, cart tables.
Outside calls: the payment provider's API.
On failure: provider errors surface as exceptions to `RestErrorHandler`; no retry is visible.

Flow: Customer registration and login
Trigger: POST /api/v1/customer/register -> `AuthenticateCustomerApi.register`
Steps:
1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects a user name already used in the store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the customer with `getCustomerModel`.
3. `CustomerServiceImpl.saveOrUpdate` saves it.
4. `AuthenticationManager.authenticate` logs the new customer in.
5. `UserDetailsService.loadUserByUsername` loads the details.
6. `JWTTokenUtil.generateToken` returns a JWT.
Reads: `COUNTRY`, `CUSTOMER_OPTION`, `LANGUAGE`, `SM_GROUP`, `ZONE`.
Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
Outside calls: none shown; a registration email is possible via `EmailTemplatesUtils.sendRegistrationEmail` (inferred).
On failure: a duplicate user name stops the flow before saving; other errors reach `RestErrorHandler`.

Flow: Create or update a product
Trigger: POST /api/v1/private/product -> `ProductApi.create`
Steps:
1. `ProductCommonFacadeImpl.saveProduct` loads any existing product with `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` copies the request onto the entity.
3. `ProductServiceImpl.saveProduct` saves the product and its children.
4. Product events go to `IndexProductEventListener`, which refreshes search (inferred from `PublishProductAspect`).
Reads: `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
Writes: `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_ATTRIBUTE`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_IMAGE`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT`.
Outside calls: the search engine through `SearchServiceImpl` (inferred).
On failure: errors reach `RestErrorHandler`. No group check appears in this flow, unlike `CategoryApi.create`.

Flow: Admin order status change
Trigger: PUT /api/v1/private/orders/{id}/status -> `OrderApi.updateOrderStatus`
Steps:
1. `AuthorizationUtils.authenticatedUser` gets the staff user or throws `UnauthorizedException`.
2. `AuthorizationUtils.authorizeUser` checks group and store access.
3. `OrderServiceImpl.getOrder` loads the order.
4. `facade.OrderFacadeImpl.updateOrderStatus` builds a status history entry with `setCustomerNotified(0)`.
5. `OrderServiceImpl.addOrderStatusHistory` saves it.
Reads: `MERCHANT_STORE`, `USERS`.
Writes: `ORDERS`, `ORDER_STATUS_HISTORY` and other order child tables.
Outside calls: none shown.
On failure: `ServiceException` is caught and printed with `printStackTrace`, so the caller may see success anyway.

Flow: Configure a payment module
Trigger: POST /api/v1/private/modules/payment -> `PaymentApi.configure`
Steps:
1. `PaymentServiceImpl.getPaymentMethods` lists available modules via `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.getPaymentModulesConfigured` loads the current settings.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` validates with `PaymentModule.validateModuleConfiguration`.
4. Existing settings are decrypted with `EncryptionImpl.decrypt` and parsed by `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. The merged JSON is encrypted with `EncryptionImpl.encrypt` and saved by `MerchantConfigurationServiceImpl.saveOrUpdate`.
Reads: `MODULE_CONFIGURATION`.
Writes: `MERCHANT_CONFIGURATION`.
Outside calls: none.
On failure: invalid keys raise exceptions from the module's validation. Shipping modules follow the same path in `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.

=== risks ===
Risk: Reads that write or delete data
Where: `ShoppingCartServiceImpl.getByCode`
Why: It calls `SalesManagerEntityServiceImpl.delete`; GET cart, total and shipping endpoints write cart and quote tables. Caching, retries or crawlers can change data.

Risk: Error handler can crash itself
Where: `RestErrorHandler.handleServiceException`
Why: The `Exception` handler calls `Objects.requireNonNull(exception.getCause())`; the `ServiceRuntimeException` handler dereferences a null cause. Errors without a cause then fail inside the handler.

Risk: Payment endpoints with no visible logic
Where: `OrderPaymentApi.capturePayment`, `OrderPaymentApi.refundPayment`, `OrderPaymentApi.authorizePayment`
Why: Their flows show no project calls. They may be stubs, so capture and refund may not work (inferred).

Risk: Order and payment consistency unclear
Where: `facade.OrderFacadeImpl.processOrder`
Why: Checkout writes 14 tables and calls a payment provider. No transaction boundary is visible, so partial orders or charges without orders are possible (inferred).

Risk: Inconsistent staff authorization
Where: `ProductApi.create`, `MerchantStoreApi.validateUserPermission`
Why: Some private endpoints call `AuthorizationUtils.authorizeUser`, others show no check. Whether Spring Security config covers them is an analysis gap (DI and config not visible).

Risk: Order status errors swallowed
Where: `facade.OrderFacadeImpl.updateOrderStatus`
Why: It calls `ServiceException.printStackTrace`, so a failed status update may return success to the admin.

Risk: Category delete removes products
Where: `CategoryApi.delete`
Why: Its writes include `PRODUCT`, `PRODUCT_PRICE` and other product tables. Deleting a category may delete its products through JPA cascades.

Risk: Two handlers on one URL
Where: `ProductApi.changeProductOrder`, `ProductApi.update`
Why: Both are mapped to PATCH /api/v1/private/product/{id}. Which one Spring picks depends on parameters; one may never run.

Risk: Module options parsed under the wrong check
Where: `ConfigurationModulesLoader.loadIntegrationConfigurations`
Why: It reads `integrationOptions` only when `integrationKeys` is present. Options saved without keys are lost silently.

Risk: Duplicate facade classes
Where: `facade.CustomerFacadeImpl`, `customer.CustomerFacadeImpl`, `facade.OrderFacadeImpl`, `order.OrderFacadeImpl`
Why: Same names in different packages do overlapping work. A fix in one copy can miss the other.

=== risks.questions ===
- Are `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` finished, or stubs?
- Which Spring Security rules protect `/api/v1/private/**`, and why do only some controllers call `AuthorizationUtils`?
- Why does `ShoppingCartServiceImpl.getByCode` delete data, and which data?
- Is checkout meant to be one transaction across order, payment and cart?
- Which payment, shipping and file storage modules are used in production?
- What is Drools used for, and where are its rule files?
- Which of the two `CustomerFacade`, `OrderFacade` and `ShoppingCartFacade` versions is current?
- Why is the root package called `salesmanager`, and what does "tiles" refer to?

=== controllers ===
- AbstractController: base class for older controllers (inferred; not in the digest's flows).
- AuthenticateCustomerApi: customer login, registration, token refresh and password change.
- AuthenticateUserApi: staff login and JWT token refresh.
- CacheApi: clears a store's cache entries.
- CatalogApi: manages catalogs and their category entries.
- CategoryApi: public category browsing and admin category create, update, move, delete.
- ConfigurationsApi: lists and creates payment and shipping configurations; handlers show no logic.
- ContactApi: sends the public contact form as an email.
- ContentAdministrationApi: content file browser: list, upload, rename, remove, download images.
- ContentApi: CMS pages, boxes and files, public reads and admin edits.
- CustomerApi: admin and self-service customer profile, address and delete.
- CustomerNewsletterApi: newsletter subscribe, update and unsubscribe.
- CustomerReviewApi: reviews written about customers.
- DefaultController: returns application version and build time at the root URL.
- FileUploadExceptionAdvice: handles upload errors such as size limits (inferred from name).
- FilesController: serves static store files and protected digital product downloads.
- ImagesController: serves product and store images, with a placeholder when missing.
- MarketPlaceApi: marketplace view of a store and store signup.
- MerchantStoreApi: create, update and list stores, child stores, branding and logo.
- ModulesApi: integration module endpoints (inferred from name; not in the entry-point table).
- OptinApi: creates opt-in (consent) definitions.
- OrderApi: checkout, customer order list, admin order list, status and customer updates.
- OrderPaymentApi: payment init, capturable orders, transactions, authorize, capture, refund.
- OrderShippingApi: shipping quotes for a cart.
- OrderStatusHistoryApi: lists and adds order status history entries.
- OrderTotalApi: calculates cart and order totals.
- PaymentApi: lists and configures payment modules for a store.
- ProductApi: version 1 product create, update, delete, list and category links.
- ProductApiV2: version 2 product endpoints using variants.
- ProductAttributeOptionApi: product options, option values and product attributes.
- ProductGroupApi: product groups such as featured items.
- ProductImageApi: upload, update, list and delete product images.
- ProductInventoryApi: stock records per product or SKU.
- ProductManufacturerApi: manufacturer create, read, update, delete and lists.
- ProductPriceApi: prices per product or inventory record.
- ProductPropertySetApi: option sets (property sets) tied to product types.
- ProductRelationshipApi: related products for a product.
- ProductReviewApi: product reviews by customers.
- ProductTypeApi: product type definitions.
- ProductVariantApi: variants (SKUs) of a product.
- ProductVariantGroupApi: groups of variants sharing images.
- ProductVariationApi: option-value combinations and variant price calculation.
- PublicConfigsApi: public store configuration for the front end.
- ReferencesApi: countries, zones, currencies, languages and measures.
- ResetCustomerPasswordApi: customer password reset request, verify and change.
- ResetUserPasswordApi: staff password reset request, verify and change.
- RestErrorHandler: turns exceptions into JSON error responses with HTTP status.
- SearchApi: product search and autocomplete.
- SearchToolsApi: triggers search re-indexing.
- SecurityApi: lists groups and permissions.
- ShippingConfigurationApi: shipping modules, origin and package definitions.
- ShippingExpeditionApi: shipping expedition settings and ship-to countries.
- ShopErrorController: catch-all handler for `/error`.
- ShoppingCartApi: create, read, modify carts and remove items.
- StoreContactRESTController: older public store info and contact endpoints.
- SystemRESTController: older system endpoints for modules and opt-ins.
- TaxClassApi: tax class management.
- TaxRatesApi: tax rate management.
- UserApi: staff user management, enable, password and profile.

=== entities ===
- AbstractUserConnection: base for social login connections (inferred from name).
- AbstractUserConnectionWithCompositeKey: social connection base mapped to `USERCONNECTION`.
- AuditSection: embedded created and modified dates and user.
- Billing: embedded billing address on customers and orders.
- Catalog: a named set of categories for a store.
- CatalogCategoryEntry: a category placed in a catalog.
- Category: product category in a tree, with lineage and depth.
- CategoryDescription: category name and text per language.
- Content: a CMS page, box or file reference.
- ContentDescription: content text per language.
- Country: a country with ISO code.
- CountryDescription: country name per language.
- CredentialsReset: embedded password reset token and expiry on customers.
- CreditCard: embedded card details on an order.
- Currency: a currency.
- Customer: a shopper account, belonging to one store.
- CustomerAttribute: a value a customer chose for a customer option.
- CustomerOptin: a customer's consent to an opt-in.
- CustomerOption: a custom customer field definition.
- CustomerOptionDescription: customer option name per language.
- CustomerOptionSet: links customer options to values.
- CustomerOptionValue: an allowed value for a customer option.
- CustomerOptionValueDescription: customer option value name per language.
- CustomerReview: a review written about a customer.
- CustomerReviewDescription: customer review text per language.
- Delivery: embedded delivery address on customers and orders.
- DigitalProduct: a downloadable file attached to a product.
- FileHistory: record of file downloads or changes (inferred from name).
- GeoZone: a group of zones, for tax or shipping (inferred).
- GeoZoneDescription: geo zone name per language.
- Group: a security group of users or customers.
- IntegrationModule: an available payment or shipping module definition.
- Language: a supported language.
- Manufacturer: a product brand or maker.
- ManufacturerDescription: manufacturer name per language.
- MerchantConfiguration: per-store settings, including encrypted module configuration.
- MerchantLog: per-store log entries, such as module errors (inferred).
- MerchantStore: a store, possibly with a parent store.
- Optin: a consent type such as newsletter.
- Optionable: interface for things with options (inferred from name).
- Order: a placed order with status, totals, addresses and payment type.
- OrderAccount: a recurring or account order (inferred from name).
- OrderAccountProduct: a product line on an order account (inferred).
- OrderAttribute: extra key-value data on an order.
- OrderProduct: a product line on an order.
- OrderProductAttribute: chosen option on an order line.
- OrderProductDownload: download right for a digital order line.
- OrderProductPrice: price on an order line.
- OrderStatusHistory: a status change on an order, with notification flag.
- OrderTotal: a total line on an order, such as subtotal, tax or shipping.
- Permission: a permission granted to groups.
- Product: a catalog product with SKU, dimensions, type and tax class.
- ProductAttribute: an option value attached to a product, selectable or display-only.
- ProductAvailability: stock quantity and order limits for a product or variant.
- ProductDescription: product name and text per language.
- ProductDimensions: embedded size and weight.
- ProductImage: a product image or video link.
- ProductImageDescription: image text per language.
- ProductOption: an option such as size or colour.
- ProductOptionDescription: option name per language.
- ProductOptionSet: a set of options for a product type.
- ProductOptionValue: a value of an option, such as red.
- ProductOptionValueDescription: option value name per language.
- ProductPrice: a price on a stock record.
- ProductPriceDescription: price label per language.
- ProductRelationship: links products to related products or groups.
- ProductReview: a customer review of a product.
- ProductReviewDescription: product review text per language.
- ProductType: a product type definition.
- ProductTypeDescription: product type name per language.
- ProductVariant: a sellable SKU of a product.
- ProductVariantGroup: a group of variants sharing images.
- ProductVariantImage: an image of a variant group.
- ProductVariantImageDescription: variant image text per language.
- ProductVariation: an option and value combination that defines variants.
- Quote: a stored shipping quote, mapped to `SHIPPING_QUOTE`.
- RemoteUser: a user from an external system (inferred from name).
- ShippingOrigin: the store's ship-from address.
- ShoppingCart: a cart identified by a code.
- ShoppingCartAttributeItem: a chosen option on a cart item.
- ShoppingCartItem: a product line in a cart.
- SystemConfiguration: global system settings.
- SystemNotification: global system notices.
- TaxClass: a tax category for products.
- TaxRate: a tax rate per country or zone.
- TaxRateDescription: tax rate name per language.
- Transaction: a payment transaction on an order.
- User: a staff user of the admin side.
- UserConnection: a social login connection.
- UserConnectionPK: composite key for user connections.
- Zone: a state or province.
- ZoneDescription: zone name per language.
