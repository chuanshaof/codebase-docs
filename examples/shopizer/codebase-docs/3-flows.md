# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

_A selection, not all of them: the model picked 8 of the flows that matter most for a newcomer, write paths first. The code has 315 entry points (313 HTTP endpoints, 2 other), 140 of which change data. Every one, with the tables it writes and reads: [api](5-api.md)._

**On this page:**
1. [Guest checkout](#guest-checkout): `POST /api/v1/cart/{code}/checkout`
2. [Start a payment](#start-a-payment): `POST /api/v1/cart/{code}/payment/init`
3. [Get a shipping quote](#get-a-shipping-quote): `POST /api/v1/cart/{code}/shipping`
4. [Add an item to a new cart](#add-an-item-to-a-new-cart): `POST /api/v1/cart`
5. [Create a product](#create-a-product): `POST /api/v1/private/product`
6. [Register a customer](#register-a-customer): `POST /api/v1/customer/register`
7. [Change an order's status](#change-an-orders-status): `PUT /api/v1/private/orders/{id}/status`
8. [Configure a payment method for a store](#configure-a-payment-method-for-a-store): `POST /api/v1/private/modules/payment`

Table and entity names are explained in [data-model](2-data-model.md).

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
  X{{"flow uses libraries and services: AmazonSimpleEmailService, Configuration, JavaMailSender, KieServices"}}
  OrderApi -.-> X
```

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

- **Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION` and lookup tables.
- **Writes:** `ORDERS` and its child tables, `SM_TRANSACTION`, `CUSTOMER`, `CUSTOMER_ATTRIBUTE` and the three cart tables.
- **Outside calls:** the store's payment provider (inferred) and mail.
- **On failure:** `RestErrorHandler` returns a JSON error. No transaction around the whole checkout is visible, so check what remains saved.

## Start a payment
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
```

1. `ShoppingCartServiceImpl.getByCode` loads the cart and refreshes its contents.
2. `PersistablePaymentPopulator.populate` turns the request into a payment object.
3. `PaymentServiceImpl.initTransaction` runs the payment, using the steps below.
4. `PaymentServiceImpl.getPaymentModulesConfigured` reads the store's payment settings.
5. `PaymentServiceImpl.getPaymentMethodByCode` finds the module that was asked for.
6. `PaymentModule.initTransaction` calls the provider. Seven implementations exist, including `Stripe3Payment`, `BraintreePayment` and `PayPalExpressCheckoutPayment`.
7. `SalesManagerEntityServiceImpl.save` stores the resulting transaction.
8. `ReadableTransactionPopulator.populate` builds the response, with a formatted amount. Logged-in customers use `POST /api/v1/auth/cart/{code}/payment/init`. It follows the same steps, after looking up the customer with `CustomerServiceImpl.getByNick`.

- **Reads:** `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
- **Writes:** `SM_TRANSACTION`, plus `SHOPPING_CART`, `SHOPPING_CART_ITEM` and `SHOPPING_CART_ATTR_ITEM`, because loading a cart may update it.
- **Outside calls:** the payment provider chosen by the store. Money orders stay offline (inferred).
- **On failure:** the provider is called before the save. If the save fails, the provider may hold a transaction that the database does not know (inferred).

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
2. `CountryServiceImpl.getByCode` finds the destination country, from the cache when possible.
3. `facade.OrderFacadeImpl.getShippingQuote` prepares the request for a quote.
4. `ShoppingCartServiceImpl.createShippingProduct` lists the items that need shipping.
5. `ShippingServiceImpl.getShippingQuote` asks the configured shipping module for prices and stores the options (inferred, beyond the digest's depth).
6. `facade.OrderFacadeImpl.getShippingSummary` reduces the quote to what the shopper needs.
7. `ReadableShippingSummaryPopulator.populate` builds the response.
8. `LabelUtils.getMessage` adds translated labels. The stored quote matters later: the total and checkout calls read it back through `ShippingQuoteServiceImpl.getShippingSummary`.

- **Reads:** `COUNTRY`, `SHIPING_ORIGIN`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`. The missing letter in `SHIPING_ORIGIN` is real.
- **Writes:** `SHIPPING_QUOTE`, `MERCHANT_LOG` and the three cart tables. The GET version for logged-in customers writes the same tables.
- **Outside calls:** UPS or USPS when the store uses `UPSShippingQuote` or `USPSShippingQuote`. Other modules calculate prices from rules or distance.
- **On failure:** details probably go to `MERCHANT_LOG` (inferred). Exceptions become JSON errors in `RestErrorHandler`.

## Add an item to a new cart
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
```

1. `facade.ShoppingCartFacadeImpl.addToCart` receives the item, the store and the language.
2. `facade.ShoppingCartFacadeImpl.uniqueShoppingCartCode` creates the code that identifies the cart from now on.
3. `facade.ShoppingCartFacadeImpl.readableShoppingCart` finishes the work. The digest stops here, but its table list shows that the product is checked and the cart saved.
4. `ReadableShoppingCartMapper.convert` builds the response for the shopper (inferred for this call). The caller must keep the returned code, because every later cart, shipping, payment and checkout call needs it. To change an existing cart, use `PUT /api/v1/cart/{code}`, handled by `ShoppingCartApi.modifyCart`. For several items at once, use `POST /api/v1/cart/{code}/multi`.

- **Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
- **Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
- **Outside calls:** none visible.
- **On failure:** exceptions reach `RestErrorHandler`, which returns a 404 for `ResourceNotFoundException` and a 400 for other service errors. Anonymous carts have no owner check visible, so the code itself gives access (inferred).

## Create a product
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

1. `ProductCommonFacadeImpl.saveProduct` receives the product, the store and the language.
2. `SalesManagerEntityService.getById` loads an existing record when the request has an id (inferred).
3. `PersistableProductMapper.merge` copies the request into a `Product`, with its descriptions, stock, prices, images and categories.
4. `ProductServiceImpl.saveProduct` saves the product and everything attached to it.
5. `PublishProductAspect` publishes a product event after the save (inferred).
6. `IndexProductEventListener.productOfEvent` reloads the full product, so the search index can be updated. The newer `POST /api/v2/private/product`, handled by `ProductApiV2.createV2`, does the same job for the version that supports variants. It may also write `PRODUCT_OPTION_VALUE`.

- **Reads:** `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
- **Writes:** `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_PRICE_DESCRIPTION`, `PRODUCT_ATTRIBUTE`, `PRODUCT_IMAGE`, `PRODUCT_IMAGE_DESCRIPTION`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT`.
- **Outside calls:** file storage for images and OpenSearch for indexing (both inferred).
- **On failure:** `productOfEvent` throws a `RuntimeException` when the reload fails. Whether that also fails the save is not visible.

## Register a customer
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

1. `facade.CustomerFacadeImpl.checkIfUserExists` checks whether the username is taken. A username is unique within one store, not across all stores.
2. `facade.CustomerFacadeImpl.registerCustomer` creates the account, using the steps below.
3. `facade.CustomerFacadeImpl.userExist` repeats the username check.
4. `facade.CustomerFacadeImpl.getCustomerModel` builds the `Customer`, including the encoded password and default groups (inferred).
5. `CustomerServiceImpl.saveOrUpdate` saves the customer.
6. `AuthenticationManager.authenticate` logs the new customer in with the password just given.
7. `UserDetailsService.loadUserByUsername` loads the login details.
8. `JWTTokenUtil.generateToken` creates the token returned to the caller. Later calls send that token. `GET /api/v1/auth/customer/refresh` replaces it before it expires.

- **Reads:** `COUNTRY`, `ZONE`, `LANGUAGE`, `CUSTOMER_OPTION`, `SM_GROUP`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
- **Outside calls:** none visible in this flow. The staff version, `CustomerApi.create`, also sends a welcome message through `facade.CustomerFacadeImpl.notifyNewCustomer`.
- **On failure:** the customer is saved before login. If login fails, the account probably exists although the caller received an error (inferred).

## Change an order's status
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

1. `AuthorizationUtils.authenticatedUser` finds the staff user, or throws `UnauthorizedException`.
2. `AuthorizationUtils.authorizeUser` checks the user's group. Anyone who is not a super administrator must also belong to the store.
3. `OrderServiceImpl.getOrder` loads the order for that store.
4. `facade.OrderFacadeImpl.updateOrderStatus` prepares a history entry, using the steps below.
5. `LabelUtils.getMessage` produces the translated comment.
6. `orderstatus.OrderStatusHistory.setCustomerNotified` is set to 0, so the entry says the customer was not told.
7. `OrderServiceImpl.addOrderStatusHistory` adds the entry and saves the order. A similar call, `POST /api/v1/private/orders/{id}/history`, lets staff add their own history entry through `facade.OrderFacadeImpl.createOrderStatus`.

- **Reads:** `USERS`, `MERCHANT_STORE`.
- **Writes:** `ORDERS`, `ORDER_STATUS_HISTORY` and the other order tables, because saving an order also saves its children.
- **Outside calls:** none visible, so no email is sent from this flow.
- **On failure:** the facade calls `printStackTrace` on a `ServiceException`. The caller may therefore see success although nothing was saved (inferred).

## Configure a payment method for a store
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

1. `PaymentServiceImpl.getPaymentMethods` lists the payment modules available to the store.
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads what the store has already set up.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` saves the change, using the steps below.
4. `PaymentModule.validateModuleConfiguration` lets the chosen module check its own settings.
5. `MerchantConfigurationServiceImpl.getMerchantConfiguration` loads the store's payment settings row.
6. `EncryptionImpl.decrypt` decrypts the stored text.
7. `ConfigurationModulesLoader.loadIntegrationConfigurations` turns the JSON into one entry per module.
8. `ConfigurationModulesLoader.toJSONString` writes the updated list back to JSON.
9. `EncryptionImpl.encrypt` encrypts it again.
10. `MerchantConfigurationServiceImpl.saveOrUpdate` stores the row. All payment methods of a store share one encrypted value, so a bad save affects every method. Shipping modules work the same way, through `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.

- **Reads:** `MODULE_CONFIGURATION`.
- **Writes:** `MERCHANT_CONFIGURATION`.
- **Outside calls:** none visible.
- **On failure:** unreadable JSON becomes a `ServiceException`. Changing the encryption key would make all saved settings unreadable (inferred).

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
