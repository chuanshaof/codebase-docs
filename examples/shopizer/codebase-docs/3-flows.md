# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

Write paths first. Steps name `class.method` from the digest. Branches deeper than the digest shows are marked "(depth limit)".

## Checkout (create an order)
**Trigger:** `POST /api/v1/cart/{code}/checkout` (guest) or `POST /api/v1/auth/cart/{code}/checkout` (logged-in) → `OrderApi.checkout`.

```mermaid
flowchart LR
  T(["POST /api/v1/cart/{code}/checkout"])
  OrderApi["OrderApi"]
  ShoppingCartServiceImpl["ShoppingCartServiceImpl"]
  CredentialsServiceImpl["CredentialsServiceImpl"]
  CustomerFacadeImpl["CustomerFacadeImpl"]
  OrderFacadeImpl["OrderFacadeImpl"]
  LocaleUtils["LocaleUtils"]
  SalesManagerEntityServiceImpl["SalesManagerEntityServiceImpl"]
  CustomerPopulator["CustomerPopulator"]
  T --> OrderApi
  OrderApi --> ShoppingCartServiceImpl
  OrderApi --> CredentialsServiceImpl
  OrderApi --> CustomerFacadeImpl
  OrderApi --> OrderFacadeImpl
  OrderApi --> LocaleUtils
  ShoppingCartServiceImpl --> SalesManagerEntityServiceImpl
  CustomerFacadeImpl --> CustomerPopulator
  OrderFacadeImpl --> ShoppingCartServiceImpl
  OrderFacadeImpl --> CustomerFacadeImpl
  CustomerPopulator --> SalesManagerEntityServiceImpl
  W[("flow writes: CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE +8")]
  OrderApi -.-> W
  X{{"flow calls outside: AmazonSimpleEmailService, ApplicationContext, Cache, Configuration"}}
  OrderApi -.-> X
```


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

```mermaid
flowchart LR
  T(["POST /api/v1/cart"])
  ShoppingCartApi["ShoppingCartApi"]
  ShoppingCartFacadeImpl["ShoppingCartFacadeImpl"]
  ShoppingCartServiceImpl["ShoppingCartServiceImpl"]
  ShoppingCartCalculationServiceImpl["ShoppingCartCalculationServiceImpl"]
  ReadableShoppingCartMapper["ReadableShoppingCartMapper"]
  ProductServiceImpl["ProductServiceImpl"]
  DateUtil["DateUtil"]
  ProductAttributeServiceImpl["ProductAttributeServiceImpl"]
  T --> ShoppingCartApi
  ShoppingCartApi --> ShoppingCartFacadeImpl
  ShoppingCartFacadeImpl --> ShoppingCartServiceImpl
  ShoppingCartFacadeImpl --> ShoppingCartCalculationServiceImpl
  ShoppingCartFacadeImpl --> ReadableShoppingCartMapper
  ShoppingCartFacadeImpl --> ProductServiceImpl
  ShoppingCartFacadeImpl --> DateUtil
  ShoppingCartFacadeImpl --> ProductAttributeServiceImpl
  ShoppingCartCalculationServiceImpl --> ShoppingCartServiceImpl
  ReadableShoppingCartMapper --> ProductAttributeServiceImpl
  ReadableShoppingCartMapper --> ShoppingCartCalculationServiceImpl
  ShoppingCartServiceImpl --> ProductServiceImpl
  W[("flow writes: SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM")]
  ShoppingCartApi -.-> W
  X{{"flow calls outside: ThreadLocal"}}
  ShoppingCartApi -.-> X
```


1. Add: `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `uniqueShoppingCartCode`, then returns `readableShoppingCart`.
2. Modify: `modifyCart` loads the cart with `getCartModel`, then updates lines (depth limit).
3. Promo: `modifyCart(code, promo)` loads by code, saves with `SalesManagerEntityServiceImpl.save`, converts with `ReadableShoppingCartMapper.convert`.
4. Delete line: `removeShoppingCartItem` → `getEntryToUpdate` → `ShoppingCartServiceImpl.deleteShoppingCartItem` → `saveOrUpdate`.

**Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
**Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
**On failure:** the cart is not changed if the transaction rolls back (inferred). `ShoppingCartItemRepository.deleteById` uses raw SQL.

## Payment initialisation
**Trigger:** `POST /api/v1/cart/{code}/payment/init` or the `/auth` variant → `OrderPaymentApi.init`.

```mermaid
flowchart LR
  T(["POST /api/v1/cart/{code}/payment/init"])
  OrderPaymentApi["OrderPaymentApi"]
  ShoppingCartServiceImpl["ShoppingCartServiceImpl"]
  PersistablePaymentPopulator["PersistablePaymentPopulator"]
  PaymentServiceImpl["PaymentServiceImpl"]
  ReadableTransactionPopulator["ReadableTransactionPopulator"]
  SalesManagerEntityServiceImpl["SalesManagerEntityServiceImpl"]
  PricingServiceImpl["PricingServiceImpl"]
  BeanStreamPayment["BeanStreamPayment"]
  T --> OrderPaymentApi
  OrderPaymentApi --> ShoppingCartServiceImpl
  OrderPaymentApi --> PersistablePaymentPopulator
  OrderPaymentApi --> PaymentServiceImpl
  OrderPaymentApi --> ReadableTransactionPopulator
  ShoppingCartServiceImpl --> SalesManagerEntityServiceImpl
  PersistablePaymentPopulator --> PricingServiceImpl
  PaymentServiceImpl --> BeanStreamPayment
  PaymentServiceImpl --> SalesManagerEntityServiceImpl
  ReadableTransactionPopulator --> PricingServiceImpl
  ShoppingCartServiceImpl --> PricingServiceImpl
  W[("flow writes: SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION")]
  OrderPaymentApi -.-> W
  X{{"flow calls outside: Cache"}}
  OrderPaymentApi -.-> X
```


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

```mermaid
flowchart LR
  T(["POST /api/v1/cart/{code}/shipping"])
  OrderShippingApi["OrderShippingApi"]
  ShoppingCartFacadeImpl["ShoppingCartFacadeImpl"]
  CountryServiceImpl["CountryServiceImpl"]
  OrderFacadeImpl["OrderFacadeImpl"]
  ReadableShippingSummaryPopulator["ReadableShippingSummaryPopulator"]
  LabelUtils["LabelUtils"]
  ShoppingCartServiceImpl["ShoppingCartServiceImpl"]
  ShippingServiceImpl["ShippingServiceImpl"]
  T --> OrderShippingApi
  OrderShippingApi --> ShoppingCartFacadeImpl
  OrderShippingApi --> CountryServiceImpl
  OrderShippingApi --> OrderFacadeImpl
  OrderShippingApi --> ReadableShippingSummaryPopulator
  OrderShippingApi --> LabelUtils
  ShoppingCartFacadeImpl --> ShoppingCartServiceImpl
  OrderFacadeImpl --> ShoppingCartServiceImpl
  OrderFacadeImpl --> ShippingServiceImpl
  ShippingServiceImpl --> CountryServiceImpl
  W[("flow writes: MERCHANT_LOG, SHIPPING_QUOTE, SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM")]
  OrderShippingApi -.-> W
  X{{"flow calls outside: ApplicationContext, Cache, KieServices, ThreadLocal"}}
  OrderShippingApi -.-> X
```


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

```mermaid
flowchart LR
  T(["POST /api/v1/customer/register"])
  AuthenticateCustomerApi["AuthenticateCustomerApi"]
  CustomerFacadeImpl["CustomerFacadeImpl"]
  JWTTokenUtil["JWTTokenUtil"]
  CustomerServiceImpl["CustomerServiceImpl"]
  CustomerPopulator["CustomerPopulator"]
  SalesManagerEntityServiceImpl["SalesManagerEntityServiceImpl"]
  CountryServiceImpl["CountryServiceImpl"]
  ZoneServiceImpl["ZoneServiceImpl"]
  T --> AuthenticateCustomerApi
  AuthenticateCustomerApi --> CustomerFacadeImpl
  AuthenticateCustomerApi --> JWTTokenUtil
  CustomerFacadeImpl --> CustomerServiceImpl
  CustomerFacadeImpl --> CustomerPopulator
  CustomerServiceImpl --> SalesManagerEntityServiceImpl
  CustomerPopulator --> CountryServiceImpl
  CustomerPopulator --> ZoneServiceImpl
  CustomerPopulator --> SalesManagerEntityServiceImpl
  W[("flow writes: CUSTOMER, CUSTOMER_ATTRIBUTE")]
  AuthenticateCustomerApi -.-> W
  X{{"flow calls outside: AuthenticationManager, Cache, PasswordEncoder, UserDetailsService"}}
  AuthenticateCustomerApi -.-> X
```


1. Register: `facade.CustomerFacadeImpl.checkIfUserExists` rejects duplicates per store.
2. `registerCustomer` → `getCustomerModel` → `CustomerServiceImpl.saveOrUpdate`.
3. Both paths: `AuthenticationManager.authenticate`, then `UserDetailsService.loadUserByUsername`.
4. `JWTTokenUtil.generateToken` returns the token.
5. Refresh: `AuthenticateCustomerApi.refreshToken` → `JWTTokenUtil.canTokenBeRefreshed` → `refreshToken`.

**Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`. **Reads:** `SM_GROUP`, `LANGUAGE`, `COUNTRY`, `ZONE`, `CUSTOMER_OPTION`.
**On failure:** bad credentials fail inside `AuthenticationManager`. The customer row is already saved if login fails after registration (inferred).

## Create or update a product (v1)
**Trigger:** `POST /api/v1/private/product`, `PUT /api/v1/private/product/{id}` → `ProductApi.create` / `update`.

```mermaid
flowchart LR
  T(["POST /api/v1/private/product"])
  ProductApi["ProductApi"]
  ProductCommonFacadeImpl["ProductCommonFacadeImpl"]
  SalesManagerEntityServiceImpl["SalesManagerEntityServiceImpl"]
  PersistableProductMapper["PersistableProductMapper"]
  ProductServiceImpl["ProductServiceImpl"]
  ManufacturerServiceImpl["ManufacturerServiceImpl"]
  ProductTypeServiceImpl["ProductTypeServiceImpl"]
  DateUtil["DateUtil"]
  T --> ProductApi
  ProductApi --> ProductCommonFacadeImpl
  ProductCommonFacadeImpl --> SalesManagerEntityServiceImpl
  ProductCommonFacadeImpl --> PersistableProductMapper
  ProductCommonFacadeImpl --> ProductServiceImpl
  PersistableProductMapper --> ManufacturerServiceImpl
  PersistableProductMapper --> ProductTypeServiceImpl
  PersistableProductMapper --> DateUtil
  ProductServiceImpl --> SalesManagerEntityServiceImpl
  W[("flow writes: PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION, PRODUCT_IMAGE, PRODUCT_IMAGE_DESCRIPTION +4")]
  ProductApi -.-> W
  X{{"flow calls outside: ApplicationEventPublisher"}}
  ProductApi -.-> X
```


1. `ProductCommonFacadeImpl.saveProduct` loads any existing product (`SalesManagerEntityService.getById`).
2. `PersistableProductMapper.merge` copies request fields onto the entity.
3. `ProductServiceImpl.saveProduct` persists it (depth limit).
4. Product events trigger `IndexProductEventListener` to refresh the search index (inferred link).

**Writes:** `PRODUCT` and its child tables (descriptions, availability, prices, images, attributes, relationships, variants).
**Reads:** `CATEGORY`, `MANUFACTURER`, `PRODUCT_TYPE`, `LANGUAGE`.
**On failure:** no authorization call is visible in this flow; it relies on URL security.

## Configure a payment or shipping module
**Trigger:** `POST /api/v1/private/modules/payment` → `PaymentApi.configure`; `POST /api/v1/private/modules/shipping` → `ShippingConfigurationApi.configure`.

```mermaid
flowchart LR
  T(["POST /api/v1/private/modules/payment"])
  PaymentApi["PaymentApi"]
  PaymentServiceImpl["PaymentServiceImpl"]
  ModuleConfigurationServiceImpl["ModuleConfigurationServiceImpl"]
  MerchantConfigurationServiceImpl["MerchantConfigurationServiceImpl"]
  EncryptionImpl["EncryptionImpl"]
  ConfigurationModulesLoader["ConfigurationModulesLoader"]
  BeanStreamPayment["BeanStreamPayment"]
  BraintreePayment["BraintreePayment"]
  T --> PaymentApi
  PaymentApi --> PaymentServiceImpl
  PaymentServiceImpl --> ModuleConfigurationServiceImpl
  PaymentServiceImpl --> MerchantConfigurationServiceImpl
  PaymentServiceImpl --> EncryptionImpl
  PaymentServiceImpl --> ConfigurationModulesLoader
  PaymentServiceImpl --> BeanStreamPayment
  PaymentServiceImpl --> BraintreePayment
  W[("flow writes: MERCHANT_CONFIGURATION")]
  PaymentApi -.-> W
  X{{"flow calls outside: Cache"}}
  PaymentApi -.-> X
```


1. `PaymentServiceImpl.getPaymentMethods` lists modules from `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `savePaymentModuleConfiguration` calls `PaymentModule.validateModuleConfiguration`.
3. It reads the merchant config, decrypts with `EncryptionImpl.decrypt`, parses with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
4. It merges, serialises (`toJSONString`), encrypts and saves via `MerchantConfigurationServiceImpl.saveOrUpdate`.
5. Shipping follows the same steps with `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.

**Writes:** `MERCHANT_CONFIGURATION`. **Reads:** `MODULE_CONFIGURATION`.
**On failure:** parse errors become `ServiceException`. A bad key would make every stored config unreadable (inferred).

## Admin order status change
**Trigger:** `PUT /api/v1/private/orders/{id}/status` → `OrderApi.updateOrderStatus`; `POST .../{id}/history` → `OrderStatusHistoryApi.create`.

```mermaid
flowchart LR
  T(["PUT /api/v1/private/orders/{id}/status"])
  OrderApi["OrderApi"]
  AuthorizationUtils["AuthorizationUtils"]
  OrderServiceImpl["OrderServiceImpl"]
  OrderFacadeImpl["OrderFacadeImpl"]
  UserFacadeImpl["UserFacadeImpl"]
  LabelUtils["LabelUtils"]
  LocaleUtils["LocaleUtils"]
  ServiceException["ServiceException"]
  T --> OrderApi
  OrderApi --> AuthorizationUtils
  OrderApi --> OrderServiceImpl
  OrderApi --> OrderFacadeImpl
  AuthorizationUtils --> UserFacadeImpl
  OrderFacadeImpl --> LabelUtils
  OrderFacadeImpl --> LocaleUtils
  OrderFacadeImpl --> OrderServiceImpl
  OrderFacadeImpl --> ServiceException
  W[("flow writes: ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE, ORDER_PRODUCT_DOWNLOAD, ORDER_PRODUCT_PRICE +2")]
  OrderApi -.-> W
  X{{"flow calls outside: ApplicationContext"}}
  OrderApi -.-> X
```


1. `AuthorizationUtils.authenticatedUser` and `authorizeUser` check role and store; superadmins skip the store check.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` with `customerNotified = 0`.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.

**Writes:** `ORDERS`, `ORDER_STATUS_HISTORY` and other order tables. **Reads:** `MERCHANT_STORE`, `USERS`.
**On failure:** `updateOrderStatus` catches `ServiceException` and calls `printStackTrace`; the caller may see success.

## Delete a category
**Trigger:** `DELETE /api/v1/private/category/{id}` → `CategoryApi.delete`.

```mermaid
flowchart LR
  T(["DELETE /api/v1/private/category/{id}"])
  CategoryApi["CategoryApi"]
  UserFacadeImpl["UserFacadeImpl"]
  CategoryFacadeImpl["CategoryFacadeImpl"]
  LanguageServiceImpl["LanguageServiceImpl"]
  CategoryServiceImpl["CategoryServiceImpl"]
  UserServiceImpl["UserServiceImpl"]
  ReadableUserPopulator["ReadableUserPopulator"]
  ProductServiceImpl["ProductServiceImpl"]
  T --> CategoryApi
  CategoryApi --> UserFacadeImpl
  CategoryApi --> CategoryFacadeImpl
  UserFacadeImpl --> LanguageServiceImpl
  CategoryFacadeImpl --> CategoryServiceImpl
  UserFacadeImpl --> UserServiceImpl
  UserFacadeImpl --> ReadableUserPopulator
  CategoryServiceImpl --> ProductServiceImpl
  W[("flow writes: CATEGORY, CATEGORY_DESCRIPTION, PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_AVAILABILITY, PRODUCT_DESCRIPTION +8")]
  CategoryApi -.-> W
  X{{"flow calls outside: ApplicationEventPublisher, Cache"}}
  CategoryApi -.-> X
```


1. `UserFacadeImpl.authenticatedUser` and `authorizedGroup` check the admin.
2. `CategoryFacadeImpl.deleteCategory` → `getOne` → `deleteCategory(Category)` (depth limit).

**Writes:** `CATEGORY`, `CATEGORY_DESCRIPTION`, and also `PRODUCT` with all product child tables and reviews.
**On failure:** unknown. The product writes suggest a cascade that may delete or rewrite products; check before using in production.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
