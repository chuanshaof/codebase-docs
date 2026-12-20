# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

_A selection, not all of them: the model picked 10 of the flows that matter most for a newcomer, write paths first. The code has 315 entry points (313 HTTP endpoints, 2 other), 140 of which change data. Every one, with the tables it writes and reads: [api](5-api.md)._

**On this page:**
1. [Checkout as a logged-in customer](#checkout-as-a-logged-in-customer): POST /api/v1/auth/cart/{code}/checkout
2. [Guest checkout](#guest-checkout): POST /api/v1/cart/{code}/checkout
3. [Start a payment](#start-a-payment): POST /api/v1/cart/{code}/payment/init
4. [Add to and change a cart](#add-to-and-change-a-cart): POST /api/v1/cart; PUT /api/v1/cart/{code}
5. [Shipping quote for a cart](#shipping-quote-for-a-cart): POST /api/v1/cart/{code}/shipping
6. [Customer registration and login](#customer-registration-and-login): POST /api/v1/customer/register; POST /api/v1/customer/login
7. [Create or update a product](#create-or-update-a-product): POST /api/v1/private/product; PUT /api/v1/private/product/{id}
8. [Configure a payment module](#configure-a-payment-module): POST /api/v1/private/modules/payment
9. [Change an order's status](#change-an-orders-status): PUT /api/v1/private/orders/{id}/status
10. [Customer password reset](#customer-password-reset): POST /api/v1/customer/password/reset/request

Table and entity names are explained in [data-model](2-data-model.md).

## Checkout as a logged-in customer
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
2. `ShoppingCartServiceImpl.getByCode` loads the cart and its items.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` and `OrderServiceImpl.caculateOrderTotal` add shipping, tax and totals.
5. `PersistablePaymentPopulator.populate` reads the payment; `OrderServiceImpl.processOrder` saves the order and runs payment (inferred).
6. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` updates the cart; `facade.OrderFacadeImpl.notify` sends the email asynchronously.
7. `order.OrderFacadeImpl.orderConfirmation` builds the confirmation response.

- **Reads:** `COUNTRY`, `CURRENCY`, `LANGUAGE`, `MERCHANT_CONFIGURATION`, `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_DIGITAL`, `SHIPPING_QUOTE`, `TAX_CLASS`, `TAX_RATE`, `ZONE`.
- **Writes:** `ORDERS`, `ORDER_PRODUCT`, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `SHOPPING_CART`, `CUSTOMER` and related order tables.
- **Outside calls:** the payment provider through `PaymentModule` (inferred); mail through the email service.
- **On failure:** exceptions reach `RestErrorHandler`; whether order and payment roll back together is not visible in the digest.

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
2. `CredentialsServiceImpl.validateCredentials` checks the supplied credentials.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds a customer and saves it through `CustomerServiceImpl.saveOrUpdate`.
4. `facade.CustomerFacadeImpl.checkIfUserExists` checks the user name in this store.
5. `facade.OrderFacadeImpl.processOrder` runs the same order path as the logged-in checkout.
6. `order.OrderFacadeImpl.orderConfirmation` returns the confirmation.

- **Reads:** same as logged-in checkout, plus `CUSTOMER_OPTION`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, the order tables, `SM_TRANSACTION` and the cart tables.
- **Outside calls:** payment provider (inferred) and order email.
- **On failure:** errors become JSON through `RestErrorHandler`. A customer row may already be saved when the order fails (inferred).

## Start a payment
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
2. `PersistablePaymentPopulator.populate` turns the request into a payment.
3. `PaymentServiceImpl.initTransaction` finds configured modules with `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` calls the chosen provider, such as `Stripe3Payment` or `BraintreePayment`.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` formats the amount with `PricingServiceImpl.getDisplayAmount`.

- **Reads:** `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
- **Writes:** `SM_TRANSACTION` and the cart tables.
- **Outside calls:** the payment provider's API.
- **On failure:** provider errors surface as exceptions to `RestErrorHandler`; no retry is visible.

## Add to and change a cart
Trigger: POST /api/v1/cart -> `ShoppingCartApi.addToCart`; PUT /api/v1/cart/{code} -> `ShoppingCartApi.modifyCart`

```mermaid
flowchart LR
  T(["POST /api/v1/customers/{id}/cart"])
  ShoppingCartApi["ShoppingCartApi"]
  T --> ShoppingCartApi
```

1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode` when none exists.
2. It adds the item and returns `readableShoppingCart`.
3. For changes, `facade.ShoppingCartFacadeImpl.modifyCart` loads the cart with `getCartModel` and updates the items.
4. A promo code goes through POST /api/v1/cart/{code}/promo/{promo}, saved with `SalesManagerEntityServiceImpl.save`.
5. `ReadableShoppingCartMapper.convert` builds the response.

- **Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`.
- **Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
- **Outside calls:** none.
- **On failure:** unknown products or carts raise exceptions mapped by `RestErrorHandler`, often to 404 via `ResourceNotFoundException`.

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
5. `facade.OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the answer.
6. `LabelUtils.getMessage` adds translated labels.

- **Reads:** `COUNTRY`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `SHIPING_ORIGIN`.
- **Writes:** `SHIPPING_QUOTE`, `MERCHANT_LOG` and the cart tables.
- **Outside calls:** carrier APIs such as `UPSShippingQuote` and `USPSShippingQuote`, when configured.
- **On failure:** carrier errors are probably logged to `MERCHANT_LOG` (inferred from the write); the rest goes to `RestErrorHandler`.

## Customer registration and login
Trigger: POST /api/v1/customer/register -> `AuthenticateCustomerApi.register`; POST /api/v1/customer/login -> `AuthenticateCustomerApi.authenticate`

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

1. `facade.CustomerFacadeImpl.checkIfUserExists` rejects a user name already used in this store.
2. `facade.CustomerFacadeImpl.registerCustomer` builds the customer with `getCustomerModel` and saves it with `CustomerServiceImpl.saveOrUpdate`.
3. Spring's `AuthenticationManager.authenticate` checks the password.
4. `UserDetailsService.loadUserByUsername` loads the account.
5. `JWTTokenUtil.generateToken` returns a JWT.

- **Reads:** `COUNTRY`, `CUSTOMER_OPTION`, `LANGUAGE`, `SM_GROUP`, `ZONE`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
- **Outside calls:** none in the flow.
- **On failure:** a bad password fails in `AuthenticationManager.authenticate`; the response mapping is not visible in the digest.

## Create or update a product
Trigger: POST /api/v1/private/product -> `ProductApi.create`; PUT /api/v1/private/product/{id} -> `ProductApi.update`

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
4. Product events are published, and `IndexProductEventListener` updates the search index (inferred from the events setup).

- **Reads:** `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`.
- **Writes:** `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_ATTRIBUTE`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_IMAGE`, `PRODUCT_RELATIONSHIP`, `PRODUCT_VARIANT` and description tables.
- **Outside calls:** OpenSearch through `SearchServiceImpl` (inferred).
- **On failure:** mapping errors raise `ConversionRuntimeException`, which `RestErrorHandler` returns as 400.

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

1. `PaymentServiceImpl.getPaymentMethods` lists available modules through `ModuleConfigurationServiceImpl.getIntegrationModules`.
2. `PaymentServiceImpl.getPaymentModulesConfigured` reads the current store settings.
3. `PaymentServiceImpl.savePaymentModuleConfiguration` runs `PaymentModule.validateModuleConfiguration`.
4. It decrypts existing settings with `EncryptionImpl.decrypt` and parses them with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. It writes JSON with `ConfigurationModulesLoader.toJSONString`, encrypts it, and saves with `MerchantConfigurationServiceImpl.saveOrUpdate`.

- **Reads:** `MODULE_CONFIGURATION`.
- **Writes:** `MERCHANT_CONFIGURATION`.
- **Outside calls:** none.
- **On failure:** validation errors from the module stop the save; parse errors become `ServiceException`.

## Change an order's status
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

1. `AuthorizationUtils.authenticatedUser` and `AuthorizationUtils.authorizeUser` check the admin's group and store.
2. `OrderServiceImpl.getOrder` loads the order.
3. `facade.OrderFacadeImpl.updateOrderStatus` builds a status history entry with a translated message.
4. `OrderServiceImpl.addOrderStatusHistory` saves it.

- **Reads:** `MERCHANT_STORE`, `USERS`.
- **Writes:** `ORDERS`, `ORDER_STATUS_HISTORY`, `ORDER_TOTAL`, `ORDER_PRODUCT` and related order tables.
- **Outside calls:** none visible; the customer is marked not notified.
- **On failure:** `updateOrderStatus` calls `ServiceException.printStackTrace`, so some save errors may be swallowed.

## Customer password reset
Trigger: POST /api/v1/customer/password/reset/request -> `ResetCustomerPasswordApi.passwordResetRequest`

```mermaid
flowchart LR
  T(["POST /api/v1/customer/password/reset/request"])
  ResetCustomerPasswordApi["ResetCustomerPasswordApi"]
  CustomerFacadeImpl["CustomerFacadeImpl"]
  CustomerServiceImpl["CustomerServiceImpl"]
  DateUtil["DateUtil"]
  FilePathUtils["FilePathUtils"]
  LanguageServiceImpl["LanguageServiceImpl"]
  SalesManagerEntityServiceImpl["SalesManagerEntityServiceImpl"]
  EmailUtils["EmailUtils"]
  T --> ResetCustomerPasswordApi
  ResetCustomerPasswordApi --> CustomerFacadeImpl
  CustomerFacadeImpl --> CustomerServiceImpl
  CustomerFacadeImpl --> DateUtil
  CustomerFacadeImpl --> FilePathUtils
  CustomerFacadeImpl --> LanguageServiceImpl
  CustomerServiceImpl --> SalesManagerEntityServiceImpl
  CustomerFacadeImpl --> EmailUtils
  EmailUtils --> DateUtil
  W[("flow writes: CUSTOMER, CUSTOMER_ATTRIBUTE")]
  ResetCustomerPasswordApi -.-> W
  X{{"flow uses libraries and services: AmazonSimpleEmailService, Configuration, JavaMailSender"}}
  ResetCustomerPasswordApi -.-> X
```

1. `customer.CustomerFacadeImpl.requestPasswordReset` finds the customer with `CustomerServiceImpl.getByNick`.
2. It sets a token expiry with `DateUtil.addDaysToCurrentDate` and saves the customer.
3. `FilePathUtils.buildBaseUrl` builds the link; `resetPasswordRequest` emails it asynchronously.
4. GET /api/v1/customer/{store}/reset/{token} verifies the token via `verifyCustomerLink`.
5. POST /api/v1/customer/{store}/password/{token} encodes the new password with `PasswordEncoder.encode` and saves.

- **Reads:** `MERCHANT_CONFIGURATION`, `CUSTOMER`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
- **Outside calls:** mail through SMTP or SES.
- **On failure:** email errors happen asynchronously, so the caller sees success either way (inferred).

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
