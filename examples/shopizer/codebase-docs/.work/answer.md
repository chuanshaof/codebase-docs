=== README.md ===
> **In one line:** A multi-store e-commerce backend: catalog, carts, checkout, orders and store admin over REST.

## 1. What it does
It stores shops, products, prices, stock, customers, carts, orders and payment transactions in a relational database. It exposes a JSON REST API for storefront apps and for store administrators. It also serves product images and downloadable files by URL.

## 2. Who uses it
- **Shoppers (through a storefront app):** browse and search the catalog, fill a cart, register, log in, check out, see past orders.
- **Store administrators:** manage products, categories, content pages, customers, orders, taxes, shipping and payment setup.
- **Super-admins and marketplace owners:** create stores and admin users, manage child stores, groups and permissions.
- **Browsers and email clients:** load product images, store logos and static files.

## 3. How it works
```
  Storefront app        Admin app        Browser (images, files)
         \                  |                  /
          v                 v                 v
   +-------------------------------------------------+
   |   Shop REST API (Spring Boot, JWT login)        |
   +-------------------------------------------------+
      |              |               |             |
  Database      Payments:        Shipping:      Files: S3 / GCP / local
  (MySQL, H2)   Stripe, Braintree, UPS, USPS,   Email: AWS SES / SMTP
                PayPal, BeanStream Canada Post  Search: OpenSearch
```

## 4. Main features
- Product catalog: categories, options, variants, prices, inventory
- Several stores, with parent and child stores (marketplace)
- Shopping cart with promo codes and shipping quotes
- Checkout, order totals, taxes and payment transactions
- Customer accounts, reviews, newsletter opt-in, password reset
- Admin users, groups and permissions
- Content pages, content boxes and image/file storage
- Product search and autocomplete

## 5. How the code is organised
| Module | Holds |
|---|---|
| sm-core-model | Database entities shared by all other modules |
| sm-core | Business services, repositories, payment, shipping, storage and email modules |
| sm-core-modules | Shared contracts and constants for integration modules (inferred) |
| sm-shop-model | API request and response objects |
| sm-shop | The runnable app: REST controllers, facades, mappers, security, error handling |

## 6. Where to start reading
- **1-architecture.md:** the layers, security, and where each feature lives.
- **3-flows.md:** checkout, cart, payment and product writes, step by step.
- **The risks page:** what can break and what to ask the previous team.
- **`sm-shop/src/main/java/com/salesmanager/shop/application/ShopApplication.java`:** the app starts here.
- **`sm-shop/src/main/java/com/salesmanager/shop/store/controller/order/facade/OrderFacadeImpl.java`:** checkout logic, the flow that writes the most.

=== architecture.md ===
# Architecture

Shopizer is one Spring Boot 2.5 application (Java 11) built from five Maven modules. Requests flow controller → facade → service → repository → database. Security is JWT-based, with separate customer and admin logins.

## Modules and their roles

- **sm-shop**: the deployable app. `ShopApplication.main` starts it. Holds REST controllers (`store.api.v1`, `store.api.v2`), facades, populators and mappers, security, and `RestErrorHandler`.
- **sm-shop-model**: API objects. Naming is consistent: `Readable*` for responses, `Persistable*` for request bodies.
- **sm-core**: business services (`*ServiceImpl`), Spring Data repositories, and pluggable modules for payment, shipping, file storage (CMS) and email.
- **sm-core-model**: JPA entities such as `Product`, `Order`, `Customer`, `MerchantStore`. Almost all extend `SalesManagerEntity`.
- **sm-core-modules**: shared module contracts and constants (inferred; the digest shows only `constants.Constants` here).

## The request path

1. A controller in `sm-shop` receives the call. The store and language usually arrive as injected `MerchantStore` and `Language` arguments (see `ContentApi.addFolder`).
2. The controller calls a facade, for example `CategoryFacadeImpl` or `facade.OrderFacadeImpl`. Facades convert between API objects and entities.
3. Conversion uses two styles: older `*Populator` classes (`ReadableProductPopulator`) and newer `Mapper` implementations (42 of them, e.g. `ReadableCategoryMapper`).
4. Facades call services in `sm-core`. Most services extend `SalesManagerEntityServiceImpl`, a generic CRUD base over `JpaRepository`.
5. `SalesManagerEntityServiceImpl.save` calls `saveAndFlush`; `create` and `update` both just call `save`.
6. Repositories run JPQL/SQL. Only `ShoppingCartItemRepository.deleteById` is a raw-SQL write; other writes go through JPA saves and cascades.

## Cross-cutting parts

**Security**
- Two JWT paths: `AuthenticateCustomerApi` (customers) and `AuthenticateUserApi` (admins). Both use `JWTTokenUtil.generateToken`.
- Separate providers: `JWTCustomerAuthenticationProvider` and `JWTAdminAuthenticationProvider` check passwords with `PasswordEncoder.matches`.
- URL convention: `/api/v1/auth/**` for logged-in customers, `/api/v1/private/**` for admins (inferred from paths; filter config is not in the digest).
- Role and store checks happen in code, not annotations. Callers use `UserFacadeImpl.authorizedGroup`, `AuthorizationUtils.authorizeUser` or `MerchantStoreApi.validateUserPermission`.
- `FilesController.downloadProduct` is the only method shown using `@PreAuthorize("hasRole('PRODUCTS')")`.

**Transactions**
- `@Transactional` is visible on `ShoppingCartServiceImpl` methods (`getByCode`, `getById`, `deleteShoppingCartItem`). Other boundaries are not shown in the digest.

**Error handling**
- `RestErrorHandler` maps exceptions to JSON `ErrorEntity`: `RestApiException`, `ServiceRuntimeException`, `ConversionRuntimeException` → 400; `ResourceNotFoundException` → 404; `UnauthorizedException` → 401; any other `Exception` → 500.
- `ShopErrorController.handleCatchAllException` serves `/error`.

**Caching**
- `@Cacheable` on `CountryServiceImpl.getByCode` and `LanguageServiceImpl.getByCode`.
- `CacheUtils` wraps a Spring `Cache`; `CacheApi.clearCache` evicts a store's entries. Ehcache and Infinispan are on the classpath.

**Validation**
- Bean Validation is a dependency, but explicit checks dominate: `checkIfUserExists`, `*.exists`/`unique` endpoints, `FileNameUtils.validFileName`.

**Events and async work**
- `ProductImageServiceImpl` and `PublishProductAspect` publish product events. `IndexProductEventListener` reloads the product for the search index.
- `@Async` methods send mail: `facade.OrderFacadeImpl.notify`, `facade.CustomerFacadeImpl.notifyNewCustomer`, `EmailTemplatesUtils.sendContactEmail`.
- `ShopApplicationConfiguration.applicationReadyCode` only logs the working directory.

**Integrations**
- Payment: `PaymentModule` implementations (`Stripe3Payment`, `BraintreePayment`, `PayPalRestPayment`, `PayPalExpressCheckoutPayment`, `BeanStreamPayment`, `MoneyOrderPayment`, ...).
- Shipping: `ShippingQuoteModule` implementations (`UPSShippingQuote`, `USPSShippingQuote`, `CustomWeightBasedShippingQuote`, `StorePickupShippingQuote`, ...).
- Module settings are JSON in `MERCHANT_CONFIGURATION`, encrypted with `EncryptionImpl`.
- Files: `FileGet` has S3, GCP, local and Infinispan implementations. Email: `SESEmailSenderImpl` or `DefaultEmailSenderImpl`, with Freemarker templates.
- Search: `SearchServiceImpl` delegates to an OpenSearch `SearchModule`. Drools rules load through `DroolsBeanFactory`.

## Where each feature lives

- **Catalog products (v1)**: `ProductApi` → `ProductCommonFacadeImpl` → `ProductServiceImpl` → `Product`.
- **Catalog products (v2, variants)**: `ProductApiV2`, `ProductVariantApi`, `ProductVariationApi`, `ProductVariantGroupApi` → `ProductVariant`, `ProductVariation`.
- **Options and attributes**: `ProductAttributeOptionApi` → `ProductOptionFacadeImpl` → `ProductOption`, `ProductOptionValue`, `ProductAttribute`.
- **Inventory and prices**: `ProductInventoryApi`, `ProductPriceApi` → `ProductInventoryFacadeImpl`, `ProductPriceFacadeImpl` → `ProductAvailability`, `ProductPrice`.
- **Categories**: `CategoryApi` → `CategoryFacadeImpl` → `CategoryServiceImpl` → `Category`.
- **Catalogs**: `CatalogApi` → `CatalogFacadeImpl` → `Catalog`, `CatalogCategoryEntry`.
- **Cart**: `ShoppingCartApi` → `facade.ShoppingCartFacadeImpl`, `shoppingCart.ShoppingCartFacadeImpl` → `ShoppingCartServiceImpl` → `ShoppingCart`.
- **Checkout and orders**: `OrderApi`, `OrderTotalApi`, `OrderShippingApi` → `facade.OrderFacadeImpl` → `OrderServiceImpl` → `Order`.
- **Payments**: `OrderPaymentApi`, `PaymentApi` → `PaymentServiceImpl` → `Transaction`, `MerchantConfiguration`.
- **Shipping setup**: `ShippingConfigurationApi`, `ShippingExpeditionApi` → `ShippingServiceImpl`, `ShippingFacadeImpl` → `ShippingOrigin`, `MerchantConfiguration`.
- **Customers**: `CustomerApi`, `AuthenticateCustomerApi`, `ResetCustomerPasswordApi` → `facade.CustomerFacadeImpl`, `customer.CustomerFacadeImpl` → `Customer`.
- **Admin users and security**: `UserApi`, `AuthenticateUserApi`, `SecurityApi` → `UserFacadeImpl` → `User`, `Group`, `Permission`.
- **Stores**: `MerchantStoreApi`, `MarketPlaceApi` → `StoreFacadeImpl` → `MerchantStore`.
- **Content and files**: `ContentApi`, `ContentAdministrationApi`, `FilesController`, `ImagesController` → `ContentFacadeImpl` → `ContentServiceImpl` → `Content`.
- **Taxes**: `TaxClassApi`, `TaxRatesApi` → `TaxClass`, `TaxRate`.
- **Reference data**: `ReferencesApi` → `Country`, `Zone`, `Language`, `Currency`.

## Where the code breaks its own pattern

- Two facades share names: `facade.OrderFacadeImpl` and `order.OrderFacadeImpl`; the same for `CustomerFacadeImpl` and `ShoppingCartFacadeImpl`. Checkout uses both order facades.
- Populators and mappers coexist for the same job.
- Authorization is sometimes checked in the controller, sometimes not at all in the visible call tree (e.g. `ProductApi.create`).
- `SearchToolsApi.contact` handles search indexing; `ProductGroupApi.creteGroup` is misspelled.
- `ContentApi.addFolder` is mapped to `DELETE /content/folder` and has an empty body.
- Some GET endpoints write data (cart reads, shipping quotes); see the risks page.

=== flows.md ===
# Main flows

Write paths first. Steps name `class.method` from the digest. Branches deeper than the digest shows are marked "(depth limit)".

## Checkout (create an order)
**Trigger:** `POST /api/v1/cart/{code}/checkout` (guest) or `POST /api/v1/auth/cart/{code}/checkout` (logged-in) → `OrderApi.checkout`.

1. Logged-in path: `CustomerServiceImpl.getByNick` loads the customer.
2. `ShoppingCartServiceImpl.getByCode` loads the cart (`@Transactional`).
3. Guest path: `CredentialsServiceImpl.validateCredentials`, then `facade.CustomerFacadeImpl.populateCustomerModel` saves a customer via `CustomerServiceImpl.saveOrUpdate`.
4. `facade.OrderFacadeImpl.processOrder`: builds the order (`PersistableOrderApiPopulator`, `OrderProductPopulator`), gets the shipping summary, computes totals (`OrderServiceImpl.caculateOrderTotal`).
5. It populates payment (`PersistablePaymentPopulator`), marks the customer anonymous if needed, calls `OrderServiceImpl.processOrder`.
6. It saves the cart (`saveOrUpdateShoppingCart`) and sends mail with `@Async notify`.
7. `order.OrderFacadeImpl.orderConfirmation` builds the response.

**Writes:** `ORDERS`, `ORDER_PRODUCT*`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `CUSTOMER`, `SHOPPING_CART*`.
**Reads:** `PRODUCT`, `TAX_RATE`, `TAX_CLASS`, `SHIPPING_QUOTE`, `MERCHANT_CONFIGURATION`, `COUNTRY`, `ZONE`.
**Outside calls:** the payment module inside `OrderServiceImpl.processOrder` (inferred; depth limit), mail.
**On failure:** exceptions go to `RestErrorHandler`. Whether payment and order save roll back together is not visible.

## Add to cart and change the cart
**Trigger:** `POST /api/v1/cart`, `PUT /api/v1/cart/{code}`, `POST /api/v1/cart/{code}/multi`, `POST /api/v1/cart/{code}/promo/{promo}`, `DELETE /api/v1/cart/{code}/product/{sku}` → `ShoppingCartApi`.

1. Add: `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `uniqueShoppingCartCode`, then returns `readableShoppingCart`.
2. Modify: `modifyCart` loads the cart with `getCartModel`, then updates lines (depth limit).
3. Promo: `modifyCart(code, promo)` loads by code, saves with `SalesManagerEntityServiceImpl.save`, converts with `ReadableShoppingCartMapper.convert`.
4. Delete line: `removeShoppingCartItem` → `getEntryToUpdate` → `ShoppingCartServiceImpl.deleteShoppingCartItem` → `saveOrUpdate`.

**Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
**Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
**On failure:** the cart is not changed if the transaction rolls back (inferred). `ShoppingCartItemRepository.deleteById` uses raw SQL.

## Payment initialisation
**Trigger:** `POST /api/v1/cart/{code}/payment/init` or the `/auth` variant → `OrderPaymentApi.init`.

1. Load customer (auth path) and cart (`ShoppingCartServiceImpl.getByCode`).
2. `PersistablePaymentPopulator.populate` builds the payment.
3. `PaymentServiceImpl.initTransaction` reads configured modules (`getPaymentModulesConfigured`), picks one (`getPaymentMethodByCode`).
4. It calls `PaymentModule.initTransaction` on the chosen provider (Stripe, Braintree, PayPal, ...).
5. It saves a `Transaction` via `SalesManagerEntityServiceImpl.save`.
6. `ReadableTransactionPopulator.populate` formats the response.

**Writes:** `SM_TRANSACTION`, `SHOPPING_CART*`. **Reads:** `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
**Outside calls:** the payment provider.
**On failure:** provider errors surface through `RestErrorHandler`; no retry is visible.

## Shipping quote
**Trigger:** `POST /api/v1/cart/{code}/shipping` or `GET /api/v1/auth/cart/{code}/shipping` → `OrderShippingApi.shipping`.

1. Load the cart (`facade.ShoppingCartFacadeImpl.getShoppingCartModel`).
2. Guest path: `CountryServiceImpl.getByCode` (`@Cacheable`) resolves the address country.
3. `facade.OrderFacadeImpl.getShippingQuote` → `ShoppingCartServiceImpl.createShippingProduct` → `ShippingServiceImpl.getShippingQuote`.
4. `getShippingSummary` and `ReadableShippingSummaryPopulator.populate` build the response; `LabelUtils.getMessage` adds labels.

**Writes:** `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART*`. Note: the GET variant writes too.
**Reads:** `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `SHIPING_ORIGIN`, `COUNTRY`, `PRODUCT`.
**Outside calls:** the `ShippingQuoteModule` in use (UPS, USPS, custom rules...).
**On failure:** module errors are probably logged to `MERCHANT_LOG` (inferred).

## Customer registration and login
**Trigger:** `POST /api/v1/customer/register` → `AuthenticateCustomerApi.register`; `POST /api/v1/customer/login` → `authenticate`.

1. Register: `facade.CustomerFacadeImpl.checkIfUserExists` rejects duplicates per store.
2. `registerCustomer` → `getCustomerModel` → `CustomerServiceImpl.saveOrUpdate`.
3. Both paths: `AuthenticationManager.authenticate`, then `UserDetailsService.loadUserByUsername`.
4. `JWTTokenUtil.generateToken` returns the token.
5. Refresh: `AuthenticateCustomerApi.refreshToken` → `JWTTokenUtil.canTokenBeRefreshed` → `refreshToken`.

**Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`. **Reads:** `SM_GROUP`, `LANGUAGE`, `COUNTRY`, `ZONE`, `CUSTOMER_OPTION`.
**On failure:** bad credentials fail inside `AuthenticationManager`. The customer row is already saved if login fails after registration (inferred).

## Create or update a product (v1)
**Trigger:** `POST /api/v1/private/product`, `PUT /api/v1/private/product/{id}` → `ProductApi.create` / `update`.

1. `ProductCommonFacadeImpl.saveProduct` loads any existing product (`SalesManagerEntityService.getById`).
2. `PersistableProductMapper.merge` copies request fields onto the entity.
3. `ProductServiceImpl.saveProduct` persists it (depth limit).
4. Product events trigger `IndexProductEventListener` to refresh the search index (inferred link).

**Writes:** `PRODUCT` and its child tables (descriptions, availability, prices, images, attributes, relationships, variants).
**Reads:** `CATEGORY`, `MANUFACTURER`, `PRODUCT_TYPE`, `LANGUAGE`.
**On failure:** no authorization call is visible in this flow; it relies on URL security.

## Configure a payment or shipping module
**Trigger:** `POST /api/v1/private/modules/payment` → `PaymentApi.configure`; `POST /api/v1/private/modules/shipping` → `ShippingConfigurationApi.configure`.

1. `PaymentServiceImpl.getPaymentMethods` lists modules from `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `savePaymentModuleConfiguration` calls `PaymentModule.validateModuleConfiguration`.
3. It reads the merchant config, decrypts with `EncryptionImpl.decrypt`, parses with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
4. It merges, serialises (`toJSONString`), encrypts and saves via `MerchantConfigurationServiceImpl.saveOrUpdate`.
5. Shipping follows the same steps with `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.

**Writes:** `MERCHANT_CONFIGURATION`. **Reads:** `MODULE_CONFIGURATION`.
**On failure:** parse errors become `ServiceException`. A bad key would make every stored config unreadable (inferred).

## Admin order status change
**Trigger:** `PUT /api/v1/private/orders/{id}/status` → `OrderApi.updateOrderStatus`; `POST .../{id}/history` → `OrderStatusHistoryApi.create`.

1. `AuthorizationUtils.authenticatedUser` and `authorizeUser` check role and store; superadmins skip the store check.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` with `customerNotified = 0`.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.

**Writes:** `ORDERS`, `ORDER_STATUS_HISTORY` and other order tables. **Reads:** `MERCHANT_STORE`, `USERS`.
**On failure:** `updateOrderStatus` catches `ServiceException` and calls `printStackTrace`; the caller may see success.

## Delete a category
**Trigger:** `DELETE /api/v1/private/category/{id}` → `CategoryApi.delete`.

1. `UserFacadeImpl.authenticatedUser` and `authorizedGroup` check the admin.
2. `CategoryFacadeImpl.deleteCategory` → `getOne` → `deleteCategory(Category)` (depth limit).

**Writes:** `CATEGORY`, `CATEGORY_DESCRIPTION`, and also `PRODUCT` with all product child tables and reviews.
**On failure:** unknown. The product writes suggest a cascade that may delete or rewrite products; check before using in production.

=== risks.md ===
# Risks

Ranked by impact. Several depend on analysis gaps: 119 flows and 58 data-access entries were cut, and DI or security config is not visible.

1. **Deleting a category may delete products.** `CategoryApi.delete` → `CategoryFacadeImpl.deleteCategory` writes `PRODUCT`, `PRODUCT_PRICE`, `PRODUCT_REVIEW` and more. A cascade on the category-product link could remove catalog data. Verify the JPA cascade before any admin deletes a category.

2. **Store isolation is checked by hand, and not everywhere.** `AuthorizationUtils.authorizeUser` and `MerchantStoreApi.validateUserPermission` check store access. Many private writes show no such call, e.g. `ProductApi.create`, `ContentApi.createPage`, `CatalogApi.createCatalog`. An admin of store A might edit store B (inferred; depends on unseen security config).

3. **The error handler can itself throw.** `RestErrorHandler.handleServiceException(Exception)` calls `Objects.requireNonNull(exception.getCause())`. An exception without a cause throws inside the handler. The `ServiceRuntimeException` handler dereferences `getCause()` without a null check too. Clients then get no JSON error body (inferred).

4. **Payment capture, refund and authorize do nothing visible.** `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` make no project calls. `PaymentServiceImpl.processCapturePayment` and `processRefund` exist but are not reached. Admins may believe money moved when it did not.

5. **GET requests write data.** `ShoppingCartApi.getByCode`, `OrderTotalApi.calculateTotal` and `OrderShippingApi.shipping` (GET) write cart, `SHIPPING_QUOTE` and `MERCHANT_LOG` rows. `ShoppingCartServiceImpl.getByCode` calls `delete`. Retries, prefetching or caches can change carts unexpectedly.

6. **Order status errors are swallowed.** `facade.OrderFacadeImpl.updateOrderStatus` catches `ServiceException` and calls `printStackTrace`. The history row may not be saved while the API reports success.

7. **Product reads crash on incomplete data.** `ReadableProductPopulator.populate` unboxes `availability.getProductQuantity()` after treating it as nullable. It reads owner billing country and zone without null checks. Any failure becomes `ConversionException` and fails the whole product response.

8. **Module config parsing bug.** `ConfigurationModulesLoader.loadIntegrationConfigurations` tests `integrationKeys != null` twice; the second guard should test `integrationOptions`. Options are dropped when keys are absent. All payment and shipping setups depend on this parser.

9. **Duplicate and dead mappings.** `PATCH /api/v1/private/product/{id}` maps to both `ProductApi.changeProductOrder` and `ProductApi.update`. `ContentApi.addFolder` sits on a DELETE with an empty body. `ConfigurationsApi` and newsletter update/delete have no project calls. Clients may hit stubs silently.

10. **Parallel code paths drift apart.** Two `OrderFacadeImpl`, two `CustomerFacadeImpl` and two `ShoppingCartFacadeImpl` classes exist, plus product APIs v1 and v2. A fix in one path misses the other. `PayPalExpressCheckoutPayment.initPaypalTransaction` and `PayPalRestPayment.getAccessToken` look unused, so PayPal support may be incomplete.

Also watch: `spring.main.allow-bean-definition-overriding` is set (value not shown), which hides bean conflicts. Async mail (`@Async notify`, `EmailTemplatesUtils.sendContactEmail`) fails silently.

## Questions for the previous team

1. Does deleting a category delete its products, or only unlink them?
2. Where is store-level access enforced for `/api/v1/private/**` writes that skip `AuthorizationUtils`?
3. Are capture, refund and authorize in `OrderPaymentApi` intentionally unfinished? How are payments captured today?
4. Which payment and shipping modules run in production, and which are dead?
5. Where does the `EncryptionImpl` key live, and how is it rotated?
6. Which file storage backend (S3, GCP, local, Infinispan) and mail sender (SES or SMTP) does production use?
7. Which actuator endpoints are exposed (`management.endpoints.web.exposure.include`), and are they protected?
8. Are v1 product endpoints still used by any client, or can they be retired for v2?

=== controllers ===
- AbstractController: shared base for web controllers; role not shown in the digest (inferred).
- AuthenticateCustomerApi: customer login, registration, token refresh and password change.
- AuthenticateUserApi: admin user login and JWT token refresh.
- CacheApi: clears a store's cache entries.
- CatalogApi: admin CRUD for catalogs and their category entries.
- CategoryApi: public category browsing and admin category create, update, move, delete.
- ConfigurationsApi: admin payment and shipping configuration endpoints; bodies make no project calls.
- ContactApi: sends the store contact-form email.
- ContentAdministrationApi: admin file manager: list, upload, rename, remove, download content images.
- ContentApi: content pages, content boxes and file uploads, public and admin.
- CustomerApi: admin customer CRUD and logged-in customer profile and address updates.
- CustomerNewsletterApi: newsletter opt-in for customers; update and delete are empty.
- CustomerReviewApi: reviews written about customers: list, create, update, delete.
- DefaultController: returns application version and build timestamp at root.
- FileUploadExceptionAdvice: handles file upload errors such as size limits (inferred).
- FilesController: serves static store files and protected digital product downloads.
- ImagesController: serves product images, logos and content images, with placeholder fallback.
- MarketPlaceApi: marketplace view and store signup with email verification.
- MerchantStoreApi: admin store CRUD, branding, logo, child stores, public store info.
- ModulesApi: lists integration modules; not detailed in the digest (inferred).
- OptinApi: admin creation of opt-in (newsletter) definitions.
- OrderApi: checkout, customer order history, admin order list, status and customer updates.
- OrderPaymentApi: payment init, transaction listing; capture, refund, authorize look unimplemented.
- OrderShippingApi: shipping quotes for a cart.
- OrderStatusHistoryApi: admin read and add order status history.
- OrderTotalApi: computes cart and order totals with shipping and tax.
- PaymentApi: admin list and configure payment modules.
- ProductApi: v1 product CRUD, category links, listing and friendly-URL lookup.
- ProductApiV2: v2 product CRUD, listing, and lookups by SKU or friendly URL.
- ProductAttributeOptionApi: admin product options, option values, attributes and option images.
- ProductGroupApi: product groups (featured lists): create, update, add, remove products.
- ProductImageApi: upload, update, delete and list product images.
- ProductInventoryApi: product inventory (availability) records per product or SKU.
- ProductManufacturerApi: manufacturer CRUD and lists by store or category.
- ProductPriceApi: prices per product inventory record.
- ProductPropertySetApi: product option sets per product type.
- ProductRelationshipApi: lists products related to a product.
- ProductReviewApi: product reviews: list, create, update, delete.
- ProductTypeApi: product type CRUD.
- ProductVariantApi: v2 product variants (SKU-level) CRUD.
- ProductVariantGroupApi: v2 variant groups and their images.
- ProductVariationApi: v2 variations (option/value pairs) and variant price calculation.
- PublicConfigsApi: public store configuration for storefronts.
- ReferencesApi: countries, zones, languages, currencies and measure units.
- ResetCustomerPasswordApi: customer password reset request, token check and new password.
- ResetUserPasswordApi: admin user password reset request, token check and new password.
- RestErrorHandler: maps exceptions to JSON error responses with HTTP status.
- SearchApi: product search and autocomplete.
- SearchToolsApi: triggers search re-indexing; method misnamed `contact`.
- SecurityApi: lists security groups and permissions.
- ShippingConfigurationApi: shipping modules, origin address and package definitions.
- ShippingExpeditionApi: shipping expedition settings and ship-to countries.
- ShopErrorController: catch-all handler for `/error`.
- ShoppingCartApi: create, read, modify carts, promo codes, remove items.
- StoreContactRESTController: legacy public store info and contact endpoint.
- SystemRESTController: legacy admin endpoints for integration modules and opt-ins.
- TaxClassApi: tax class CRUD.
- TaxRatesApi: tax rate CRUD.
- UserApi: admin user CRUD, enable/disable, password change, profile.

=== entities ===
- AbstractUserConnection: base for social-login connection records (inferred).
- AbstractUserConnectionWithCompositeKey: social-login connection base with composite key, table USERCONNECTION.
- AuditSection: embedded created/modified dates and modifying user.
- Billing: embedded billing address of a customer or order.
- Catalog: named grouping of categories for a store.
- CatalogCategoryEntry: one category entry inside a catalog.
- Category: hierarchical product category of a store.
- CategoryDescription: localised name and SEO text of a category.
- Content: CMS page or content box of a store.
- ContentDescription: localised text of a content page or box.
- Country: country reference data with ISO code.
- CountryDescription: localised country name.
- CredentialsReset: embedded password-reset token and expiry.
- CreditCard: embedded card details on an order.
- Currency: currency reference data.
- Customer: shopper account, possibly anonymous, tied to one store.
- CustomerAttribute: value a customer chose for a customer option.
- CustomerOptin: a customer's opt-in to a newsletter or similar.
- CustomerOption: custom customer field definition.
- CustomerOptionDescription: localised name of a customer option.
- CustomerOptionSet: links customer options to option values.
- CustomerOptionValue: allowed value of a customer option.
- CustomerOptionValueDescription: localised name of a customer option value.
- CustomerReview: review written about a customer.
- CustomerReviewDescription: localised text of a customer review.
- Delivery: embedded delivery address.
- DigitalProduct: downloadable file attached to a product.
- FileHistory: record of file downloads or storage (inferred).
- GeoZone: geographic zone grouping (inferred).
- GeoZoneDescription: localised geo zone name.
- Group: security group of users or customers.
- IntegrationModule: available payment or shipping module definition.
- Language: supported language.
- Manufacturer: product brand or maker.
- ManufacturerDescription: localised manufacturer name.
- MerchantConfiguration: per-store key/value settings, including encrypted module configs.
- MerchantLog: per-store log entries, e.g. from shipping modules.
- MerchantStore: a shop, with parent/child stores, address, currency, languages.
- Optin: opt-in definition such as a newsletter.
- Optionable: shared contract for option-like entities (inferred).
- Order: a placed order with status, totals, addresses and payment type.
- OrderAccount: recurring or account billing for an order (inferred).
- OrderAccountProduct: product line within an order account (inferred).
- OrderAttribute: extra key/value data on an order.
- OrderProduct: one product line of an order.
- OrderProductAttribute: chosen option on an order line.
- OrderProductDownload: download right for a digital product in an order.
- OrderProductPrice: price breakdown of an order line.
- OrderStatusHistory: status change entry on an order.
- OrderTotal: one total line (subtotal, tax, shipping) of an order.
- Permission: named permission granted to groups.
- Product: catalog item with SKU, dimensions, categories, prices and images.
- ProductAttribute: an option value applied to a product, with price.
- ProductAvailability: inventory record: quantity, limits, region, prices.
- ProductDescription: localised product name and SEO text.
- ProductDimensions: embedded length, width, height, weight.
- ProductImage: image or video of a product.
- ProductImageDescription: localised image alt text.
- ProductOption: option type such as size or colour.
- ProductOptionDescription: localised option name.
- ProductOptionSet: set of options and values for a product type.
- ProductOptionValue: value of an option, e.g. "Large".
- ProductOptionValueDescription: localised option value name.
- ProductPrice: a price of an inventory record, possibly discounted.
- ProductPriceDescription: localised price label and appender.
- ProductRelationship: link between products or to a product group.
- ProductReview: customer review of a product.
- ProductReviewDescription: localised review text.
- ProductType: product type classification.
- ProductTypeDescription: localised product type name.
- ProductVariant: SKU-level variant of a product (v2).
- ProductVariantGroup: group of variants sharing images.
- ProductVariantImage: image of a variant group.
- ProductVariantImageDescription: localised variant image text.
- ProductVariation: option/value pair defining a variant.
- Quote: stored shipping quote for an order or cart.
- RemoteUser: user authenticated from an external source (inferred).
- ShippingOrigin: store's ship-from address.
- ShoppingCart: a cart identified by code, optionally tied to a customer.
- ShoppingCartAttributeItem: chosen option on a cart line.
- ShoppingCartItem: one product line in a cart.
- SystemConfiguration: global key/value system settings.
- SystemNotification: global system notification message.
- TaxClass: tax category assigned to products.
- TaxRate: tax rate by country, zone and tax class.
- TaxRateDescription: localised tax rate name.
- Transaction: payment transaction (init, authorize, capture, refund) on an order.
- User: admin user of one or more stores.
- UserConnection: social-login connection record.
- UserConnectionPK: composite key of a user connection.
- Zone: state or province reference data.
- ZoneDescription: localised zone name.
