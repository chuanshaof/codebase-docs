# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

## Checkout of a logged-in customer's cart
Trigger: `POST /api/v1/auth/cart/{code}/checkout` -> `OrderApi.checkout`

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
2. `ShoppingCartServiceImpl.getByCode` loads the cart from `SHOPPING_CART`.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` adds shipping; `OrderServiceImpl.caculateOrderTotal` computes totals.
5. `PersistablePaymentPopulator.populate` builds the payment; `OrderServiceImpl.processOrder` saves the order and payment (inferred: payment runs inside).
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `facade.OrderFacadeImpl.notify` sends emails asynchronously.
7. `order.OrderFacadeImpl.orderConfirmation` builds the response.
**Reads:** `CUSTOMER`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`, `CURRENCY`, `COUNTRY`, `ZONE`.
**Writes:** `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `ORDER_ATTRIBUTE`, `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `CUSTOMER`.
**Outside calls:** payment provider through `PaymentModule` (inferred), email.
**On failure:** exceptions reach `RestErrorHandler`; the depth limit hides whether a failed payment rolls back the order.

## Guest checkout
Trigger: `POST /api/v1/cart/{code}/checkout` -> `OrderApi.checkout`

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
2. `CredentialsServiceImpl.validateCredentials` checks the supplied password.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds the customer and saves it with `CustomerServiceImpl.saveOrUpdate`.
4. `facade.CustomerFacadeImpl.checkIfUserExists` checks the user name per store.
5. `facade.OrderFacadeImpl.processOrder` runs the same order path as the logged-in checkout.
6. `order.OrderFacadeImpl.orderConfirmation` returns the confirmation.
**Reads:** same tables as the logged-in checkout.
**Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `SM_TRANSACTION`, `SHOPPING_CART`.
**Outside calls:** payment provider (inferred), email.
**On failure:** a guest customer row may already be saved when the order fails (inferred; depends on transaction boundaries the digest does not show).

## Payment initialisation
Trigger: `POST /api/v1/auth/cart/{code}/payment/init` -> `OrderPaymentApi.init`

```mermaid
flowchart LR
  T(["POST /api/v1/auth/cart/{code}/payment/init"])
  OrderPaymentApi["OrderPaymentApi"]
  CustomerServiceImpl["CustomerServiceImpl"]
  ShoppingCartServiceImpl["ShoppingCartServiceImpl"]
  PersistablePaymentPopulator["PersistablePaymentPopulator"]
  PaymentServiceImpl["PaymentServiceImpl"]
  ReadableTransactionPopulator["ReadableTransactionPopulator"]
  SalesManagerEntityServiceImpl["SalesManagerEntityServiceImpl"]
  PricingServiceImpl["PricingServiceImpl"]
  T --> OrderPaymentApi
  OrderPaymentApi --> CustomerServiceImpl
  OrderPaymentApi --> ShoppingCartServiceImpl
  OrderPaymentApi --> PersistablePaymentPopulator
  OrderPaymentApi --> PaymentServiceImpl
  OrderPaymentApi --> ReadableTransactionPopulator
  ShoppingCartServiceImpl --> SalesManagerEntityServiceImpl
  PersistablePaymentPopulator --> PricingServiceImpl
  PaymentServiceImpl --> SalesManagerEntityServiceImpl
  ReadableTransactionPopulator --> PricingServiceImpl
  ShoppingCartServiceImpl --> PricingServiceImpl
  W[("flow writes: SHOPPING_CART, SHOPPING_CART_ATTR_ITEM, SHOPPING_CART_ITEM, SM_TRANSACTION")]
  OrderPaymentApi -.-> W
  X{{"flow calls outside: Cache"}}
  OrderPaymentApi -.-> X
```

1. `CustomerServiceImpl.getByNick` and `ShoppingCartServiceImpl.getByCode` load customer and cart.
2. `PersistablePaymentPopulator.populate` builds the payment request.
3. `PaymentServiceImpl.initTransaction` finds configured modules with `PaymentServiceImpl.getPaymentModulesConfigured` and `PaymentServiceImpl.getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the selected provider, such as `BraintreePayment` or `Stripe3Payment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` builds the response.
**Reads:** `CUSTOMER`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
**Writes:** `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
**Outside calls:** the payment provider's API.
**On failure:** provider errors surface through `RestErrorHandler`; no retry is visible.

## Add or change cart items
Trigger: `POST /api/v1/cart` -> `ShoppingCartApi.addToCart`; `PUT /api/v1/cart/{code}` -> `ShoppingCartApi.modifyCart`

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

1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `facade.ShoppingCartFacadeImpl.uniqueShoppingCartCode`.
2. For changes, `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `facade.ShoppingCartFacadeImpl.getCartModel`.
3. Promo codes go through `POST /api/v1/cart/{code}/promo/{promo}`, saved by `SalesManagerEntityServiceImpl.save`.
4. `ShoppingCartServiceImpl.deleteShoppingCartItem` removes items on `ShoppingCartApi.deleteCartItem`.
5. `ReadableShoppingCartMapper.convert` returns the cart.
**Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
**Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
**Outside calls:** none shown.
**On failure:** unknown products or carts end in `RestErrorHandler` responses.

## Shipping quote for a cart
Trigger: `POST /api/v1/cart/{code}/shipping` -> `OrderShippingApi.shipping`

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
2. `CountryServiceImpl.getByCode` resolves the delivery country.
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured `ShippingQuoteModule`.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` build the answer.
**Reads:** `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
**Writes:** `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`.
**Outside calls:** carrier APIs such as `UPSShippingQuote` or `USPSShippingQuote`.
**On failure:** carrier errors are likely logged to `MERCHANT_LOG` (inferred from the write).

## Create or update a product (admin)
Trigger: `POST /api/v1/private/product` -> `ProductApi.create`; `POST /api/v2/private/product` -> `ProductApiV2.createV2`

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

1. `ProductCommonFacadeImpl.saveProduct` loads any existing product by id.
2. `PersistableProductMapper.merge` copies request data onto the entity.
3. `ProductServiceImpl.saveProduct` saves product, descriptions, availability, prices and images.
4. `PublishProductAspect` publishes a product event (inferred); `IndexProductEventListener` reloads it for search.
**Reads:** `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
**Writes:** `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_VARIANT`, `PRODUCT_RELATIONSHIP`.
**Outside calls:** search index through `SearchModule` (inferred).
**On failure:** `ConversionRuntimeException` gives 400; other errors give 500 through `RestErrorHandler`.

## Customer registration and login
Trigger: `POST /api/v1/customer/register` -> `AuthenticateCustomerApi.register`; `POST /api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`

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
2. `facade.CustomerFacadeImpl.registerCustomer` builds the customer with `facade.CustomerFacadeImpl.getCustomerModel`.
3. `CustomerServiceImpl.saveOrUpdate` saves it; `PasswordEncoder.encode` hashes the password (inferred, via `CustomerPopulator`).
4. `AuthenticationManager.authenticate` logs the customer in.
5. `UserDetailsService.loadUserByUsername` loads details; `JWTTokenUtil.generateToken` returns a JWT.
**Reads:** `COUNTRY`, `ZONE`, `LANGUAGE`, `CUSTOMER_OPTION`, `SM_GROUP`.
**Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
**Outside calls:** none beyond Spring Security.
**On failure:** bad credentials fail in `AuthenticationManager.authenticate`; handling is outside the digest.

## Configure a payment module (admin)
Trigger: `POST /api/v1/private/modules/payment` -> `PaymentApi.configure`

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

1. `PaymentServiceImpl.getPaymentMethods` lists modules through `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.savePaymentModuleConfiguration` validates with `PaymentModule.validateModuleConfiguration`.
3. `MerchantConfigurationServiceImpl.getMerchantConfiguration` loads current settings; `EncryptionImpl.decrypt` decrypts them.
4. `ConfigurationModulesLoader.loadIntegrationConfigurations` parses JSON; `ConfigurationModulesLoader.toJSONString` writes it back.
5. `EncryptionImpl.encrypt` and `MerchantConfigurationServiceImpl.saveOrUpdate` store the result.
**Reads:** `MODULE_CONFIGURATION`.
**Writes:** `MERCHANT_CONFIGURATION`.
**Outside calls:** none.
**On failure:** parse errors become `ServiceException` from `ConfigurationModulesLoader.loadIntegrationConfigurations`.

## Change an order's status (admin)
Trigger: `PUT /api/v1/private/orders/{id}/status` -> `OrderApi.updateOrderStatus`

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

1. `AuthorizationUtils.authenticatedUser` and `AuthorizationUtils.authorizeUser` check role and store access.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` entry.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.
**Reads:** `MERCHANT_STORE`, `USERS`.
**Writes:** `ORDERS`, `ORDER_STATUS_HISTORY`, `ORDER_TOTAL`, `ORDER_PRODUCT`.
**Outside calls:** customer email may follow (inferred from `EmailTemplatesUtils.sendUpdateOrderStatusEmail`).
**On failure:** a `ServiceException` is printed with `printStackTrace` and swallowed, so the caller may see success.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
