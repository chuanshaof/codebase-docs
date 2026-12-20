# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

## Checkout by a logged-in customer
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
2. `ShoppingCartServiceImpl.getByCode` loads and refreshes the cart.
3. `OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. It gets shipping with `ShippingQuoteServiceImpl.getShippingSummary` and totals with `OrderServiceImpl.caculateOrderTotal`.
5. `PersistablePaymentPopulator.populate` builds the payment; `OrderServiceImpl.processOrder` saves the order and takes payment (inferred).
6. `ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `OrderFacadeImpl.notify` sends the confirmation asynchronously.
7. `OrderFacadeImpl.orderConfirmation` builds the response.
**Reads:** `COUNTRY`, `CURRENCY`, `LANGUAGE`, `MERCHANT_CONFIGURATION`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `ZONE`.
**Writes:** `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `CUSTOMER`, `SHOPPING_CART` and their child tables.
**Outside calls:** the store's payment module (inferred); email through the async notify.
**On failure:** exceptions reach `RestErrorHandler`. Whether a failed save undoes a payment is not visible: the tree stops at the depth limit.

## Checkout by a guest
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
2. `CredentialsServiceImpl.validateCredentials` checks the supplied credentials.
3. `CustomerFacadeImpl.populateCustomerModel` builds the customer and saves it with `CustomerServiceImpl.saveOrUpdate`.
4. The customer is marked not anonymous; `CustomerFacadeImpl.checkIfUserExists` checks for an existing account.
5. `OrderFacadeImpl.processOrder` runs as in the logged-in checkout.
6. `OrderFacadeImpl.orderConfirmation` builds the response, using `LocaleUtils.getLocale`.
**Reads:** same as the logged-in checkout.
**Writes:** same as the logged-in checkout, including a new `CUSTOMER` row.
**Outside calls:** payment module (inferred); email.
**On failure:** errors go to `RestErrorHandler`. A customer row may stay behind if the order fails later (inferred).

## Payment start
Trigger: `POST /api/v1/cart/{code}/payment/init` -> `OrderPaymentApi.init`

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

1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `PersistablePaymentPopulator.populate` builds the payment object.
3. `PaymentServiceImpl.initTransaction` finds the configured module with `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` formats it with `PricingServiceImpl.getDisplayAmount`.
**Reads:** `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
**Writes:** `SM_TRANSACTION`, `SHOPPING_CART` and its item tables.
**Outside calls:** the payment provider's API.
**On failure:** provider errors surface as exceptions to `RestErrorHandler`.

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

1. `ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart.
2. `CountryServiceImpl.getByCode` resolves the delivery country from cache or database.
3. `OrderFacadeImpl.getShippingQuote` builds shipping items with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules for prices.
5. `OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the result.
6. `LabelUtils.getMessage` adds translated labels.
**Reads:** `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
**Writes:** `SHIPPING_QUOTE`, `MERCHANT_LOG`, `SHOPPING_CART` and its item tables.
**Outside calls:** carriers such as UPS or USPS through `ShippingQuoteModule` (inferred).
**On failure:** errors go to `RestErrorHandler`; module errors may be logged to `MERCHANT_LOG` (inferred).

## Add to cart
Trigger: `POST /api/v1/cart` -> `ShoppingCartApi.addToCart`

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

1. `ShoppingCartFacadeImpl.addToCart` creates a new cart.
2. `ShoppingCartFacadeImpl.uniqueShoppingCartCode` generates the cart code.
3. The item is added and saved (inferred; the tree stops here).
4. `ShoppingCartFacadeImpl.readableShoppingCart` builds the response. Later changes use `PUT /api/v1/cart/{code}` -> `ShoppingCartFacadeImpl.modifyCart`, and promo codes use `POST /api/v1/cart/{code}/promo/{promo}`.
**Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
**Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
**Outside calls:** none.
**On failure:** errors go to `RestErrorHandler`.

## Create a product (admin)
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
  X{{"flow calls outside: ApplicationEventPublisher"}}
  ProductApi -.-> X
```

1. `ProductCommonFacadeImpl.saveProduct` loads any existing product with `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` copies the request into the entity.
3. `ProductServiceImpl.saveProduct` saves the product and its children.
4. Product events go to `IndexProductEventListener` for search indexing (inferred from `PublishProductAspect`). The v2 path is `POST /api/v2/private/product` -> `ProductApiV2.createV2`, which also writes option values.
**Reads:** `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
**Writes:** `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT` and description tables.
**Outside calls:** search index (inferred).
**On failure:** errors go to `RestErrorHandler`.

## Customer registration and login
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
  X{{"flow calls outside: AuthenticationManager, Cache, PasswordEncoder, UserDetailsService"}}
  AuthenticateCustomerApi -.-> X
```

1. `CustomerFacadeImpl.checkIfUserExists` rejects a duplicate user name in the store.
2. `CustomerFacadeImpl.registerCustomer` builds the customer with `getCustomerModel`.
3. `CustomerServiceImpl.saveOrUpdate` saves it.
4. `AuthenticationManager.authenticate` logs the new customer in.
5. `UserDetailsService.loadUserByUsername` loads the account.
6. `JWTTokenUtil.generateToken` returns a JWT. Login alone is `POST /api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`, steps 4 to 6.
**Reads:** `COUNTRY`, `CUSTOMER_OPTION`, `LANGUAGE`, `SM_GROUP`, `ZONE`.
**Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
**Outside calls:** none.
**On failure:** bad credentials fail in `AuthenticationManager.authenticate`.

## Change order status (admin)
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

1. `AuthorizationUtils.authenticatedUser` gets the admin or throws `UnauthorizedException`.
2. `AuthorizationUtils.authorizeUser` checks the role and the store.
3. `OrderServiceImpl.getOrder` loads the order.
4. `OrderFacadeImpl.updateOrderStatus` builds a history entry with a translated comment.
5. `OrderServiceImpl.addOrderStatusHistory` saves the status and history.
**Reads:** `MERCHANT_STORE`, `USERS`.
**Writes:** `ORDERS`, `ORDER_STATUS_HISTORY` and other order tables.
**Outside calls:** none shown.
**On failure:** a `ServiceException` is printed with `printStackTrace` and not rethrown.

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

1. `PaymentServiceImpl.getPaymentMethods` lists modules with `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads the store's current setup.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` validates keys with `PaymentModule.validateModuleConfiguration`.
4. It decrypts the stored JSON with `EncryptionImpl.decrypt` and parses it with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. It writes JSON with `ConfigurationModulesLoader.toJSONString`, encrypts with `EncryptionImpl.encrypt`, and saves via `MerchantConfigurationServiceImpl.saveOrUpdate`. Shipping modules follow the same path through `ShippingConfigurationApi.configure`.
**Reads:** `MODULE_CONFIGURATION`.
**Writes:** `MERCHANT_CONFIGURATION`.
**Outside calls:** none.
**On failure:** invalid keys fail validation and reach `RestErrorHandler`.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
