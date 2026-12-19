# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

These are the flows that move money, orders and customer data. Write paths come first. Steps come from the call trees. Many deeper calls hit the analysis depth limit.

## Checkout as a logged-in customer
Trigger: `POST /api/v1/auth/cart/{code}/checkout` → `OrderApi.checkout`.

```mermaid
flowchart LR
  T(["POST /api/v1/auth/cart/{code}/checkout"])
  OrderApi["OrderApi"]
  CustomerServiceImpl["CustomerServiceImpl"]
  ShoppingCartServiceImpl["ShoppingCartServiceImpl"]
  OrderFacadeImpl["OrderFacadeImpl"]
  SalesManagerEntityServiceImpl["SalesManagerEntityServiceImpl"]
  PersistableOrderApiPopulator["PersistableOrderApiPopulator"]
  OrderProductPopulator["OrderProductPopulator"]
  ShippingQuoteServiceImpl["ShippingQuoteServiceImpl"]
  T --> OrderApi
  OrderApi --> CustomerServiceImpl
  OrderApi --> ShoppingCartServiceImpl
  OrderApi --> OrderFacadeImpl
  ShoppingCartServiceImpl --> SalesManagerEntityServiceImpl
  OrderFacadeImpl --> PersistableOrderApiPopulator
  OrderFacadeImpl --> ShoppingCartServiceImpl
  OrderFacadeImpl --> OrderProductPopulator
  OrderFacadeImpl --> ShippingQuoteServiceImpl
  PersistableOrderApiPopulator --> CustomerServiceImpl
  W[("flow writes: CUSTOMER, CUSTOMER_ATTRIBUTE, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT, ORDER_PRODUCT_ATTRIBUTE +8")]
  OrderApi -.-> W
  X{{"flow calls outside: AmazonSimpleEmailService, ApplicationContext, Cache, Configuration"}}
  OrderApi -.-> X
```

1. `CustomerServiceImpl.getByNick` loads the customer from the token's user name.
2. `ShoppingCartServiceImpl.getByCode` loads the cart (`@Transactional`).
3. `facade.OrderFacadeImpl.processOrder` builds the order. It runs `PersistableOrderApiPopulator.populate`, `OrderProductPopulator.populate` and `ShippingQuoteServiceImpl.getShippingSummary`.
4. `OrderServiceImpl.caculateOrderTotal` computes totals. `PersistablePaymentPopulator.populate` builds the payment.
5. `OrderServiceImpl.processOrder` persists the order and transaction (inferred: it calls the payment module).
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart. `facade.OrderFacadeImpl.notify` sends mail (`@Async`).
7. `order.OrderFacadeImpl.orderConfirmation` builds the response.

Writes: `ORDERS`, `ORDER_PRODUCT*`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART*`, `CUSTOMER`. Reads: tax, product, shipping quote, currency and zone tables.
Outside calls: the payment provider (inferred), mail.
Failure: exceptions reach `RestErrorHandler`. No transaction boundary is visible over steps 3-6, so a partial write is possible (gap: depth limit).

## Guest checkout
Trigger: `POST /api/v1/cart/{code}/checkout` → `OrderApi.checkout`.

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

1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the supplied credentials.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds the customer and calls `CustomerServiceImpl.saveOrUpdate`.
4. The code sets `Customer.setAnonymous(false)`, then calls `facade.CustomerFacadeImpl.checkIfUserExists`.
5. `facade.OrderFacadeImpl.processOrder` runs as above. Inside it, `Customer.setAnonymous(true)` and `setNick(null)` appear.
6. `order.OrderFacadeImpl.orderConfirmation` builds the response.

Writes and reads: as the logged-in checkout. A `CUSTOMER` row is written before the order (inferred: every guest becomes a customer record).
Failure: if the order fails after step 3, the customer row may remain (inferred).

## Payment initialisation
Trigger: `POST /api/v1/cart/{code}/payment/init` (and `/auth/` variant) → `OrderPaymentApi.init`.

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

1. `ShoppingCartServiceImpl.getByCode` loads the cart. The `/auth/` variant first loads the customer.
2. `PersistablePaymentPopulator.populate` builds a `Payment`.
3. `PaymentServiceImpl.initTransaction` finds configured modules (`getPaymentModulesConfigured`) and the method (`getPaymentMethodByCode`).
4. `PaymentModule.initTransaction` calls the chosen provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the `Transaction`.
6. `ReadableTransactionPopulator.populate` formats the reply.

Writes: `SM_TRANSACTION`, `SHOPPING_CART*`. Reads: `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
Outside calls: the payment provider.
Failure: if the provider call succeeds and the save fails, the provider holds a transaction the database lacks (inferred).

## Add to and change the cart
Trigger: `POST /api/v1/cart` → `ShoppingCartApi.addToCart`; `PUT /api/v1/cart/{code}` → `ShoppingCartApi.modifyCart`.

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

1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `uniqueShoppingCartCode`.
2. For changes, `facade.ShoppingCartFacadeImpl.getCartModel` loads the cart, then the private `modifyCart` applies the item.
3. A promo code goes through `POST /api/v1/cart/{code}/promo/{promo}`, which calls `SalesManagerEntityServiceImpl.save`.
4. `ReadableShoppingCartMapper.convert` builds the reply.
5. Item removal uses `ShoppingCartServiceImpl.deleteShoppingCartItem`, then `saveOrUpdate`.

Writes: `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`. Reads: `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
Outside calls: none.
Failure: errors map to 400 or 404 through `RestErrorHandler`. Even `GET /api/v1/cart/{code}` writes the cart tables.

## Shipping quote
Trigger: `POST /api/v1/cart/{code}/shipping` → `OrderShippingApi.shipping`.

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

1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` (cached) resolves the delivery country.
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` build the reply. `LabelUtils.getMessage` adds labels.

Writes: `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART*`. Reads: `COUNTRY`, `SHIPING_ORIGIN`, `MODULE_CONFIGURATION`, `MERCHANT_CONFIGURATION`.
Outside calls: UPS, USPS or Canada Post when configured (inferred).
Failure: the `MERCHANT_LOG` write suggests module errors are logged per store (inferred).

## Customer registration and login
Trigger: `POST /api/v1/customer/register` → `AuthenticateCustomerApi.register`; `POST /api/v1/customer/login` → `AuthenticateCustomerApi.authenticate`.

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

1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects a duplicate user name in the store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the model (`getCustomerModel`) and saves it (`CustomerServiceImpl.saveOrUpdate`).
3. `AuthenticationManager.authenticate` checks the credentials.
4. `UserDetailsService.loadUserByUsername` loads the principal.
5. `JWTTokenUtil.generateToken` issues the token.
6. Refresh uses `JWTTokenUtil.canTokenBeRefreshed`, which checks expiry and the last password reset.

Writes: `CUSTOMER`, `CUSTOMER_ATTRIBUTE`. Reads: `SM_GROUP`, `LANGUAGE`, `COUNTRY`, `ZONE`, `CUSTOMER_OPTION`.
Outside calls: none in the tree.
Failure: a bad login throws from `AuthenticationManager`. The status depends on the security config (gap).

## Product create and update (admin, v1)
Trigger: `POST /api/v1/private/product` → `ProductApi.create`; `PUT /api/v1/private/product/{id}` → `ProductApi.update`.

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

1. `ProductCommonFacadeImpl.saveProduct` loads the existing product with `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` copies the request into the entity.
3. `ProductServiceImpl.saveProduct` persists it.
4. Product events go to `IndexProductEventListener` (inferred: through `PublishProductAspect`).

Writes: `PRODUCT` and its description, availability, price, image, attribute, relationship and variant tables. Reads: `CATEGORY`, `MANUFACTURER`, `PRODUCT_TYPE`, `LANGUAGE`.
Outside calls: the search index (inferred).
Failure: no authorization call appears in this tree. If indexing fails, `productOfEvent` throws `RuntimeException`.

## Order status change (admin)
Trigger: `PUT /api/v1/private/orders/{id}/status` → `OrderApi.updateOrderStatus`.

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

1. `AuthorizationUtils.authenticatedUser` requires a logged-in admin.
2. `AuthorizationUtils.authorizeUser` checks group, superadmin role and store access.
3. `OrderServiceImpl.getOrder` loads the order.
4. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` with `setCustomerNotified(0)`.
5. `OrderServiceImpl.addOrderStatusHistory` saves it.

Writes: `ORDERS` and order child tables, `ORDER_STATUS_HISTORY`. Reads: `MERCHANT_STORE`, `USERS`.
Outside calls: none visible.
Failure: a `ServiceException` is caught and printed with `printStackTrace`. The caller may get success without a saved change.

## Payment module configuration (admin)
Trigger: `POST /api/v1/private/modules/payment` → `PaymentApi.configure`.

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
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads current settings.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` calls `PaymentModule.validateModuleConfiguration`.
4. It reads `MerchantConfigurationServiceImpl.getMerchantConfiguration`, then `EncryptionImpl.decrypt`.
5. `ConfigurationModulesLoader.loadIntegrationConfigurations` parses and merges. `toJSONString` and `EncryptionImpl.encrypt` serialise.
6. `MerchantConfigurationServiceImpl.saveOrUpdate` stores the result.

Writes: `MERCHANT_CONFIGURATION`. Reads: `MODULE_CONFIGURATION`.
Outside calls: none.
Failure: validation errors propagate. A parse error becomes `ServiceException`. Shipping uses the same pattern in `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
