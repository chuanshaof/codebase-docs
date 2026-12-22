# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

_A selection, not all of them: the model picked 10 of the flows that matter most for a newcomer, write paths first. The code has 315 entry points (313 HTTP endpoints, 2 other), 140 of which change data. Every one, with the tables it writes and reads: [api](5-api.md)._

**On this page:**
1. [Logged-in customer checkout](#logged-in-customer-checkout): POST `/api/v1/auth/cart/{code}/checkout`
2. [Guest checkout](#guest-checkout): POST `/api/v1/cart/{code}/checkout`
3. [Add to and change a cart](#add-to-and-change-a-cart): POST `/api/v1/cart`; PUT `/api/v1/cart/{code}`
4. [Shipping quote for a cart](#shipping-quote-for-a-cart): POST `/api/v1/cart/{code}/shipping`
5. [Payment initialisation](#payment-initialisation): POST `/api/v1/cart/{code}/payment/init`
6. [Customer registration and login](#customer-registration-and-login): POST `/api/v1/customer/register`; POST `/api/v1/customer/login`
7. [Create a product (v1)](#create-a-product-v1): POST `/api/v1/private/product`
8. [Delete a category](#delete-a-category): DELETE `/api/v1/private/category/{id}`
9. [Change order status](#change-order-status): PUT `/api/v1/private/orders/{id}/status`
10. [Configure a payment module](#configure-a-payment-module): POST `/api/v1/private/modules/payment`

Table and entity names are explained in [data-model](2-data-model.md).

## Logged-in customer checkout
Trigger: POST `/api/v1/auth/cart/{code}/checkout` -> `OrderApi.checkout`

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
  W[("flow writes: CUSTOMER, CUSTOMER_ATTRIBUTE, MERCHANT_LOG, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +19")]
  OrderApi -.-> W
  X{{"flow uses libraries and services: AmazonSimpleEmailService, Configuration, JavaMailSender, KieServices"}}
  OrderApi -.-> X
```

1. `CustomerServiceImpl.getByNick` loads the customer from the principal name.
2. `ShoppingCartServiceImpl.getByCode` loads the cart; missing cart throws `ResourceNotFoundException`.
3. `facade.OrderFacadeImpl.processOrder` builds the order with `PersistableOrderApiPopulator.populate` and copies lines with `OrderProductPopulator.populate`.
4. `ShippingQuoteServiceImpl.getShippingSummary` loads the chosen quote, when a quote id is sent.
5. `OrderServiceImpl.caculateOrderTotal` recalculates; a different `Payment.amount` throws `ConversionException`.
6. `OrderServiceImpl.processOrder` charges through `PaymentServiceImpl.processPayment`, saves the order and transactions, decrements stock.
7. `facade.ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` stores the order id on the cart.
8. `facade.OrderFacadeImpl.notify` sends email when `ORDER_EMAIL_API` is "true".
9. `order.OrderFacadeImpl.orderConfirmation` builds the response.

- **Reads:** `CUSTOMER`, `SHOPPING_CART`, `SHIPPING_QUOTE`, `TAX_RATE`, `TAX_CLASS`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT_DIGITAL`, `CURRENCY`.
- **Writes:** `ORDERS`, `ORDER_PRODUCT` and its children, `ORDER_TOTAL`, `ORDER_STATUS_HISTORY`, `SM_TRANSACTION`, `PRODUCT_AVAILABILITY`, `SHOPPING_CART`, `CUSTOMER`, `MERCHANT_LOG`.
- **Outside calls:** payment provider through `PaymentModule.authorize` or `authorizeAndCapture`; mail server.
- **On failure:** any exception is logged and answered with 503 and an empty body. A payment may already be taken (inferred).

## Guest checkout
Trigger: POST `/api/v1/cart/{code}/checkout` -> `OrderApi.checkout`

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
  W[("flow writes: CUSTOMER, CUSTOMER_ATTRIBUTE, MERCHANT_LOG, ORDERS, ORDER_ATTRIBUTE, ORDER_PRODUCT +19")]
  OrderApi -.-> W
  X{{"flow uses libraries and services: AmazonSimpleEmailService, Configuration, JavaMailSender, KieServices"}}
  OrderApi -.-> X
```

1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. If a password is sent, `CredentialsServiceImpl.validateCredentials` checks it.
3. `facade.CustomerFacadeImpl.populateCustomerModel` builds a `Customer` with `CustomerPopulator.populate`.
4. With a password, the customer becomes non-anonymous; `checkIfUserExists` blocks duplicates with a 409.
5. `facade.OrderFacadeImpl.processOrder` runs the same steps as the logged-in checkout.
6. Inside, an existing nick without customer id makes the customer anonymous again.
7. `order.OrderFacadeImpl.orderConfirmation` builds the response.

- **Reads:** same as logged-in checkout, plus `COUNTRY`, `ZONE`, `CUSTOMER_OPTION`, `CUSTOMER_OPTION_VALUE`.
- **Writes:** same tables as logged-in checkout, including a new `CUSTOMER` row.
- **Outside calls:** payment provider; mail server.
- **On failure:** `CredentialsException` becomes a 412; others become `ServiceRuntimeException`, answered 400 by `RestErrorHandler`.

## Add to and change a cart
Trigger: POST `/api/v1/cart` -> `ShoppingCartApi.addToCart`; PUT `/api/v1/cart/{code}` -> `ShoppingCartApi.modifyCart`

```mermaid
flowchart LR
  T(["POST /api/v1/customers/{id}/cart"])
  ShoppingCartApi["ShoppingCartApi"]
  T --> ShoppingCartApi
```

1. `facade.ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode`.
2. `createCartItem` loads the product by sku and rejects other stores, unavailable items, zero stock or future dates.
3. `readableShoppingCart` adds the item or raises quantity of an identical line without attributes.
4. For changes, `modifyCart` sets the new quantity; quantity 0 calls `ShoppingCartServiceImpl.deleteShoppingCartItem`.
5. A promo code is stored with its date when the cart has none.
6. The cart is saved, reloaded and priced by `shoppingCartCalculationService.calculate`.
7. `ReadableShoppingCartMapper.convert` returns lines, totals and promo state.

- **Reads:** `PRODUCT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_VARIANT`, `TAX_CLASS`, `TAX_RATE`, `MERCHANT_CONFIGURATION`.
- **Writes:** `SHOPPING_CART`, `SHOPPING_CART_ITEM`, `SHOPPING_CART_ATTR_ITEM`.
- **Outside calls:** none.
- **On failure:** `ResourceNotFoundException` gives 404; plain `Exception` for unavailable items reaches the generic 500 handler.

## Shipping quote for a cart
Trigger: POST `/api/v1/cart/{code}/shipping` -> `OrderShippingApi.shipping`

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

1. `facade.ShoppingCartFacadeImpl.getShoppingCartModel` loads the cart; `CountryServiceImpl.getByCode` resolves the delivery country.
2. `facade.OrderFacadeImpl.getShippingQuote` builds shipping products via `ShoppingCartServiceImpl.createShippingProduct`.
3. `ShippingServiceImpl.getShippingQuote` loads configuration and origin, falling back to the store address.
4. It rejects countries outside national or supported lists, and picks the first active non-processor module.
5. Free shipping above the configured total returns early.
6. Pre-processors may switch module; the module's `getShippingQuotes` returns options.
7. One option is selected by price type; post-processors run.
8. Each option is saved as a quote row with the cart id.
9. `getShippingSummary` and `ReadableShippingSummaryPopulator.populate` format the answer.

- **Reads:** `COUNTRY`, `SHIPING_ORIGIN`, `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`.
- **Writes:** `SHIPPING_QUOTE`, `SHOPPING_CART` tables, `MERCHANT_LOG`.
- **Outside calls:** carrier APIs such as USPS over HTTP in `USPSShippingQuote.getShippingQuotes`.
- **On failure:** module errors are logged and swallowed; other errors become `ServiceException`.

## Payment initialisation
Trigger: POST `/api/v1/cart/{code}/payment/init` -> `OrderPaymentApi.init`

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
2. `PersistablePaymentPopulator.populate` builds the payment model.
3. `PaymentServiceImpl.initTransaction` loads configured modules from merchant configuration.
4. It rejects missing, unconfigured or inactive modules.
5. The module's `initTransaction` starts the provider transaction.
6. `transactionService.save` stores the result.
7. `ReadableTransactionPopulator.populate` formats the response.

- **Reads:** `MERCHANT_CONFIGURATION`, `MODULE_CONFIGURATION`, `PRODUCT`, `CUSTOMER` (auth variant).
- **Writes:** `SM_TRANSACTION`, `SHOPPING_CART` tables.
- **Outside calls:** payment provider SDK, e.g. Stripe, Braintree or PayPal.
- **On failure:** `ServiceException` with the module name; mapping to HTTP status depends on the controller (not shown).

## Customer registration and login
Trigger: POST `/api/v1/customer/register` -> `AuthenticateCustomerApi.register`; POST `/api/v1/customer/login` -> `AuthenticateCustomerApi.authenticate`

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

1. Registration sets user name to email; `checkIfUserExists` returns 409 for duplicates.
2. Billing country is required by `Validate.notNull`.
3. `facade.CustomerFacadeImpl.registerCustomer` builds the model and calls `CustomerServiceImpl.saveOrUpdate`.
4. The `AuthenticationManager` authenticates the new credentials.
5. `UserDetailsService.loadUserByUsername` reloads the user.
6. `JWTTokenUtil.generateToken` returns the token with the customer id.
7. Login runs steps 4 to 6 only.

- **Reads:** `COUNTRY`, `ZONE`, `LANGUAGE`, `SM_GROUP`, `CUSTOMER_OPTION`, `CUSTOMER_OPTION_VALUE`.
- **Writes:** `CUSTOMER`, `CUSTOMER_ATTRIBUTE`.
- **Outside calls:** none visible.
- **On failure:** registration auth failure returns 404; bad login returns 401; other login errors return 500.

## Create a product (v1)
Trigger: POST `/api/v1/private/product` -> `ProductApi.create`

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

1. `ProductCommonFacadeImpl.saveProduct` loads an existing product when an id is given.
2. `PersistableProductMapper.merge` sets sku, manufacturer, type, descriptions, categories, variants, inventory and images.
3. Unknown manufacturer, type, language or category codes throw `ConversionException`.
4. Without inventory, a default availability is taken from the variants.
5. `ProductServiceImpl.saveProduct` requires at least one availability and creates or updates the product.
6. New images go to file storage through `productImageService.addProductImage`; dropped images are deleted.

- **Reads:** `CATEGORY`, `CATEGORY_DESCRIPTION`, `LANGUAGE`, `MANUFACTURER`, `PRODUCT_TYPE`, `PRODUCT_VARIATION`.
- **Writes:** `PRODUCT`, `PRODUCT_DESCRIPTION`, `PRODUCT_AVAILABILITY`, `PRODUCT_PRICE`, `PRODUCT_IMAGE`, `PRODUCT_VARIANT`, `PRODUCT_ATTRIBUTE`, `PRODUCT_RELATIONSHIP`.
- **Outside calls:** product file storage (S3, GCP or Infinispan, depending on configuration).
- **On failure:** mapping errors become `ConversionRuntimeException` (400); image save errors are only logged.

## Delete a category
Trigger: DELETE `/api/v1/private/category/{id}` -> `CategoryApi.delete`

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
```

1. `UserFacadeImpl.authenticatedUser` and `authorizedGroup` require superadmin, admin, catalogue or retail admin.
2. `CategoryFacadeImpl.deleteCategory` loads the category.
3. `CategoryServiceImpl.delete` collects all subcategories by lineage.
4. It loads products of those categories.
5. Products in several categories lose these categories; products only there are deleted.
6. `ProductServiceImpl.delete` removes images, reviews and relationships, then the product.
7. The category row is deleted.

- **Reads:** `LANGUAGE`, `PERMISSION`, `USERS`.
- **Writes:** `CATEGORY`, `CATEGORY_DESCRIPTION`, `PRODUCT` and its child tables, `PRODUCT_REVIEW`, `PRODUCT_RELATIONSHIP`.
- **Outside calls:** file storage, removing product images.
- **On failure:** `UnauthorizedException` gives 401; service errors propagate to `RestErrorHandler`.

## Change order status
Trigger: PUT `/api/v1/private/orders/{id}/status` -> `OrderApi.updateOrderStatus`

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

1. `AuthorizationUtils.authenticatedUser` and `authorizeUser` require an order-capable admin group for this store.
2. `OrderServiceImpl.getOrder` loads the order; missing order gives a 412.
3. `OrderStatus.valueOf` (not found in code) parses the raw request body.
4. `facade.OrderFacadeImpl.updateOrderStatus` returns early when status is unchanged.
5. It creates a history entry with a localized comment.
6. `OrderServiceImpl.addOrderStatusHistory` saves it.

- **Reads:** `ORDERS`, `USERS`, `PERMISSION`, `MERCHANT_STORE`, `LANGUAGE`.
- **Writes:** `ORDERS`, `ORDER_STATUS_HISTORY` and other order tables.
- **Outside calls:** none; the customer is not notified (`setCustomerNotified(0)`).
- **On failure:** an invalid status gives 500; save errors are printed and swallowed, so the caller sees success.

## Configure a payment module
Trigger: POST `/api/v1/private/modules/payment` -> `PaymentApi.configure`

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

1. `PaymentServiceImpl.getPaymentMethods` lists available modules from `ModuleConfigurationServiceImpl`.
2. `getPaymentModulesConfigured` reads current settings.
3. `savePaymentModuleConfiguration` asks the module to `validateModuleConfiguration`.
4. It decrypts existing settings with `EncryptionImpl.decrypt` and parses them.
5. The module entry is replaced and the map serialised to JSON.
6. The JSON is encrypted and saved through `MerchantConfigurationServiceImpl.saveOrUpdate`.

- **Reads:** `MODULE_CONFIGURATION`, `MERCHANT_CONFIGURATION`.
- **Writes:** `MERCHANT_CONFIGURATION`.
- **Outside calls:** none.
- **On failure:** `IntegrationException` from validation is rethrown; other errors become `ServiceException`.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
