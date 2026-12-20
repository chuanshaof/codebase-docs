# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

_A selection, not all of them: the model picked 9 of the flows that matter most for a newcomer, write paths first. The code has 315 entry points (313 HTTP endpoints, 2 other), 140 of which change data. Every one, with the tables it writes and reads: [api](5-api.md)._

**On this page:**
1. [Checkout of a cart](#checkout-of-a-cart): POST /api/v1/auth/cart/{code}/checkout
2. [Guest checkout](#guest-checkout): POST /api/v1/cart/{code}/checkout
3. [Add to and change a cart](#add-to-and-change-a-cart): POST /api/v1/cart; PUT /api/v1/cart/{code}
4. [Shipping quote for a cart](#shipping-quote-for-a-cart): POST /api/v1/cart/{code}/shipping
5. [Payment initialisation](#payment-initialisation): POST /api/v1/cart/{code}/payment/init
6. [Customer registration and login](#customer-registration-and-login): POST /api/v1/customer/register
7. [Create or update a product](#create-or-update-a-product): POST /api/v1/private/product
8. [Admin order status change](#admin-order-status-change): PUT /api/v1/private/orders/{id}/status
9. [Configure a payment module](#configure-a-payment-module): POST /api/v1/private/modules/payment

Table and entity names are explained in [data-model](2-data-model.md).

## Checkout of a cart
Trigger: POST /api/v1/auth/cart/{code}/checkout -> `OrderApi.checkout`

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

1. `CustomerServiceImpl.getByNick` loads the logged-in customer.
2. `ShoppingCartServiceImpl.getByCode` loads the cart by code.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` and `OrderServiceImpl.caculateOrderTotal` compute shipping and totals.
5. `PersistablePaymentPopulator.populate` reads the payment; `OrderServiceImpl.processOrder` saves the order and payment.
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `facade.OrderFacadeImpl.notify` sends email asynchronously.
7. `order.OrderFacadeImpl.orderConfirmation` builds the confirmation response.

- **Reads:** `COUNTRY`, `CURRENCY`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`, `ZONE`.
- **Writes:** `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `CUSTOMER`.
- **Outside calls:** the payment provider through a `PaymentModule` implementation (inferred, below the depth limit); email.
- **On failure:** exceptions reach `RestErrorHandler`. Whether a failed payment rolls back the order is not visible; `processOrder` was cut at the depth limit.

## Guest checkout
Trigger: POST /api/v1/cart/{code}/checkout -> `OrderApi.checkout`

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

1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the supplied password.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds and saves the customer via `CustomerServiceImpl.saveOrUpdate`.
4. `facade.CustomerFacadeImpl.checkIfUserExists` checks the user name in the store.
5. `facade.OrderFacadeImpl.processOrder` runs the same order path as the logged-in checkout.
6. `order.OrderFacadeImpl.orderConfirmation` returns the confirmation.

- **Reads:** same as the logged-in checkout, plus `CUSTOMER_OPTION`, `LANGUAGE`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, `ORDERS` and order child tables, `SM_TRANSACTION`, cart tables.
- **Outside calls:** payment provider (inferred) and email.
- **On failure:** the customer is saved before the order. A later failure may leave a customer without an order (inferred).

## Add to and change a cart
Trigger: POST /api/v1/cart -> `ShoppingCartApi.addToCart`; PUT /api/v1/cart/{code} -> `ShoppingCartApi.modifyCart`

```mermaid
flowchart LR
  T(["POST /api/v1/customers/{id}/cart"])
  ShoppingCartApi["ShoppingCartApi"]
  T --> ShoppingCartApi
```

1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart code with `uniqueShoppingCartCode`.
2. The item is resolved against the product, its attributes and variant.
3. `facade.ShoppingCartFacadeImpl.readableShoppingCart` returns the cart with prices.
4. For changes, `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `getCartModel` and updates items.
5. A promo code goes through POST /api/v1/cart/{code}/promo/{promo}, saved with `SalesManagerEntityServiceImpl.save`.

- **Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
- **Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
- **Outside calls:** none shown.
- **On failure:** errors become JSON through `RestErrorHandler`. The cart code is the only key, so anyone with it can change the cart (inferred).

## Shipping quote for a cart
Trigger: POST /api/v1/cart/{code}/shipping -> `OrderShippingApi.shipping`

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
2. `CountryServiceImpl.getByCode` resolves the delivery country, cached.
3. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products with `ShoppingCartServiceImpl.createShippingProduct`.
4. `ShippingServiceImpl.getShippingQuote` asks the configured shipping modules for options.
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the result.

- **Reads:** `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
- **Writes:** `SHIPPING_QUOTE`, `MERCHANT_LOG`, cart tables.
- **Outside calls:** carrier APIs through `ShippingQuoteModule` implementations such as `UPSShippingQuote` and `USPSShippingQuote`.
- **On failure:** messages come from `LabelUtils.getMessage`. Module errors are probably logged to `MERCHANT_LOG` (inferred from its writes).

## Payment initialisation
Trigger: POST /api/v1/cart/{code}/payment/init -> `OrderPaymentApi.init`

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

1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `PersistablePaymentPopulator.populate` builds the payment from the request.
3. `PaymentServiceImpl.initTransaction` finds configured modules with `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the selected provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` returns it with a display amount.

- **Reads:** `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
- **Writes:** `SM_TRANSACTION`, cart tables.
- **Outside calls:** the payment provider's API.
- **On failure:** provider errors surface as exceptions to `RestErrorHandler`; no retry is visible.

## Customer registration and login
Trigger: POST /api/v1/customer/register -> `AuthenticateCustomerApi.register`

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

1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects a user name already used in the store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the customer with `getCustomerModel`.
3. `CustomerServiceImpl.saveOrUpdate` saves it.
4. `AuthenticationManager.authenticate` logs the new customer in.
5. `UserDetailsService.loadUserByUsername` loads the details.
6. `JWTTokenUtil.generateToken` returns a JWT.

- **Reads:** `COUNTRY`, `CUSTOMER_OPTION`, `LANGUAGE`, `SM_GROUP`, `ZONE`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
- **Outside calls:** none shown; a registration email is possible via `EmailTemplatesUtils.sendRegistrationEmail` (inferred).
- **On failure:** a duplicate user name stops the flow before saving; other errors reach `RestErrorHandler`.

## Create or update a product
Trigger: POST /api/v1/private/product -> `ProductApi.create`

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

1. `ProductCommonFacadeImpl.saveProduct` loads any existing product with `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` copies the request onto the entity.
3. `ProductServiceImpl.saveProduct` saves the product and its children.
4. Product events go to `IndexProductEventListener`, which refreshes search (inferred from `PublishProductAspect`).

- **Reads:** `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
- **Writes:** `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_ATTRIBUTE`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_IMAGE`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT`.
- **Outside calls:** the search engine through `SearchServiceImpl` (inferred).
- **On failure:** errors reach `RestErrorHandler`. No group check appears in this flow, unlike `CategoryApi.create`.

## Admin order status change
Trigger: PUT /api/v1/private/orders/{id}/status -> `OrderApi.updateOrderStatus`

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

1. `AuthorizationUtils.authenticatedUser` gets the staff user or throws `UnauthorizedException`.
2. `AuthorizationUtils.authorizeUser` checks group and store access.
3. `OrderServiceImpl.getOrder` loads the order.
4. `facade.OrderFacadeImpl.updateOrderStatus` builds a status history entry with `setCustomerNotified(0)`.
5. `OrderServiceImpl.addOrderStatusHistory` saves it.

- **Reads:** `MERCHANT_STORE`, `USERS`.
- **Writes:** `ORDERS`, `ORDER_STATUS_HISTORY` and other order child tables.
- **Outside calls:** none shown.
- **On failure:** `ServiceException` is caught and printed with `printStackTrace`, so the caller may see success anyway.

## Configure a payment module
Trigger: POST /api/v1/private/modules/payment -> `PaymentApi.configure`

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

1. `PaymentServiceImpl.getPaymentMethods` lists available modules via `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.getPaymentModulesConfigured` loads the current settings.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` validates with `PaymentModule.validateModuleConfiguration`.
4. Existing settings are decrypted with `EncryptionImpl.decrypt` and parsed by `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. The merged JSON is encrypted with `EncryptionImpl.encrypt` and saved by `MerchantConfigurationServiceImpl.saveOrUpdate`.

- **Reads:** `MODULE_CONFIGURATION`.
- **Writes:** `MERCHANT_CONFIGURATION`.
- **Outside calls:** none.
- **On failure:** invalid keys raise exceptions from the module's validation. Shipping modules follow the same path in `ShippingServiceImpl.saveShippingQuoteModuleConfiguration`.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
