# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

## Checkout a cart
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
  X{{"flow uses libraries and services: AmazonSimpleEmailService, Configuration, JavaMailSender, KieServices"}}
  OrderApi -.-> X
```

1. `CustomerServiceImpl.getByNick` loads the logged-in customer.
2. `ShoppingCartServiceImpl.getByCode` loads the cart.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` and `OrderServiceImpl.caculateOrderTotal` compute shipping and totals.
5. `OrderServiceImpl.processOrder` saves the order and payment transaction.
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart.
7. `facade.OrderFacadeImpl.notify` sends the confirmation asynchronously.
8. `order.OrderFacadeImpl.orderConfirmation` builds the response.

- **Reads:** `COUNTRY`, `CURRENCY`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`.
- **Writes:** `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART`, `CUSTOMER`.
- **Outside calls:** payment provider through a `PaymentModule` (inferred from `PaymentServiceImpl.processPayment`); email.
- **On failure:** exceptions reach `RestErrorHandler`; the digest stops at depth limit, so rollback behaviour is not visible. The anonymous variant `POST /api/v1/cart/{code}/checkout` first creates the customer through `facade.CustomerFacadeImpl.populateCustomerModel`.

## Add to or change a cart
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
```

1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode` and adds the item.
2. `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `getCartModel` and changes items.
3. Promo codes go through `POST /api/v1/cart/{code}/promo/{promo}`, saved by `SalesManagerEntityServiceImpl.save`.
4. `ReadableShoppingCartMapper.convert` builds the response.

- **Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
- **Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
- **Outside calls:** none shown.
- **On failure:** errors map through `RestErrorHandler`. Note that reading a cart (`GET /api/v1/cart/{code}`) also writes cart tables.

## Start a payment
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
```

1. `CustomerServiceImpl.getByNick` and `ShoppingCartServiceImpl.getByCode` load customer and cart.
2. `PersistablePaymentPopulator.populate` builds the payment.
3. `PaymentServiceImpl.initTransaction` reads configured modules with `getPaymentModulesConfigured`.
4. The chosen `PaymentModule.initTransaction` runs, for example `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` formats the response.

- **Reads:** `CUSTOMER`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
- **Writes:** `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
- **Outside calls:** the payment provider API of the selected module.
- **On failure:** provider errors surface as exceptions to `RestErrorHandler` (inferred).

## Get a shipping quote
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
  X{{"flow uses libraries and services: KieServices"}}
  OrderShippingApi -.-> X
```

1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` resolves the delivery country (cached).
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the result.

- **Reads:** `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
- **Writes:** `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`.
- **Outside calls:** carrier APIs through `ShippingQuoteModule` (`UPSShippingQuote`, `USPSShippingQuote`).
- **On failure:** carrier problems are logged to `MERCHANT_LOG` (inferred from the write list).

## Create or update a product
Trigger: `POST /api/v1/private/product` -> `ProductApi.create`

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
```

1. `ProductCommonFacadeImpl.saveProduct` loads an existing product by id when given.
2. `PersistableProductMapper.merge` copies input into the `Product` entity.
3. `ProductServiceImpl.saveProduct` saves product and children.
4. Product events trigger `IndexProductEventListener` for search indexing (inferred from `PublishProductAspect`).

- **Reads:** `CATEGORY`, `MANUFACTURER`, `PRODUCT_TYPE`, `LANGUAGE`.
- **Writes:** `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_VARIANT`, `PRODUCT_RELATIONSHIP`.
- **Outside calls:** search index through `SearchServiceImpl` (inferred).
- **On failure:** errors go to `RestErrorHandler`. The v2 path `POST /api/v2/private/product` -> `ProductApiV2.createV2` writes the same tables plus option values.

## Register and log in a customer
Trigger: `POST /api/v1/customer/register` -> `AuthenticateCustomerApi.register`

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
```

1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects duplicate user names in the store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the model and calls `CustomerServiceImpl.saveOrUpdate`.
3. `AuthenticationManager.authenticate` logs the new customer in.
4. `JWTTokenUtil.generateToken` returns a JWT.

- **Reads:** `COUNTRY`, `ZONE`, `LANGUAGE`, `CUSTOMER_OPTION`, `SM_GROUP`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
- **Outside calls:** none shown.
- **On failure:** authentication errors map through `RestErrorHandler`. Login alone is `POST /api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`.

## Change order status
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
```

1. `AuthorizationUtils.authenticatedUser` and `AuthorizationUtils.authorizeUser` check the admin and store.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds an `OrderStatusHistory` entry.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.

- **Reads:** `MERCHANT_STORE`, `USERS`.
- **Writes:** `ORDERS`, `ORDER_STATUS_HISTORY`, `ORDER_TOTAL`, `ORDER_PRODUCT`.
- **Outside calls:** none shown.
- **On failure:** `updateOrderStatus` catches `ServiceException` and only prints the stack trace, so the caller may see success.

## Configure a payment module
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
```

1. `PaymentServiceImpl.getPaymentMethods` lists available modules from `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.savePaymentModuleConfiguration` validates with `PaymentModule.validateModuleConfiguration`.
3. It reads the current settings with `MerchantConfigurationServiceImpl.getMerchantConfiguration` and `EncryptionImpl.decrypt`.
4. `ConfigurationModulesLoader.toJSONString` and `EncryptionImpl.encrypt` serialize and encrypt.
5. `MerchantConfigurationServiceImpl.saveOrUpdate` stores it.

- **Reads:** `MODULE_CONFIGURATION`.
- **Writes:** `MERCHANT_CONFIGURATION`.
- **Outside calls:** none.
- **On failure:** validation errors become exceptions. The shipping equivalent is `ShippingConfigurationApi.configure`.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
