# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

## Checkout (guest or registered)
**Summary.** Turns a cart into an order and a payment. Largest write path in the system.

- **Trigger:** `POST /api/v1/cart/{code}/checkout`, `OrderApi.checkout`. The logged-in twin is `POST /api/v1/auth/cart/{code}/checkout`; it uses `CustomerServiceImpl.getByNick` and skips steps 2-3.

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
  X{{"flow calls outside: ApplicationContext, Cache, Configuration, JavaMailSender"}}
  OrderApi -.-> X
```

1. `ShoppingCartServiceImpl.getByCode` loads the cart.
2. `CredentialsServiceImpl.validateCredentials` checks the customer input.
3. `CustomerFacadeImpl.populateCustomerModel` builds the customer; `CustomerServiceImpl.saveOrUpdate` saves it.
4. `OrderFacadeImpl.processOrder` fills the order, gets `ShippingQuoteServiceImpl.getShippingSummary`, runs `OrderServiceImpl.caculateOrderTotal`, then `OrderServiceImpl.processOrder`.
5. `ShoppingCartFacadeImpl.saveOrUpdateShoppingCart`, then `OrderFacadeImpl.notify` (`@Async`) sends mail.
6. `order.OrderFacadeImpl.orderConfirmation` builds the reply.

- **Writes:** CUSTOMER, ORDERS, ORDER_PRODUCT, ORDER_TOTAL, ORDER_STATUS_HISTORY, SHOPPING_CART*, SM_TRANSACTION and more. **Reads:** PRODUCT, TAX_RATE, SHIPPING_QUOTE, MERCHANT_CONFIGURATION.
- **Outside:** payment module (inferred inside `OrderServiceImpl.processOrder`), e-mail.
- **Failure:** exceptions go to `RestErrorHandler`. The customer is saved in step 3 before the order, so a failed order can leave a customer (inferred).

## Add or change cart items
**Summary.** Builds the cart a shopper later checks out.

- **Trigger:** `POST /api/v1/cart`, `PUT /api/v1/cart/{code}`, `DELETE /api/v1/cart/{code}/product/{sku}`, `POST /api/v1/cart/{code}/promo/{promo}`.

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

1. `ShoppingCartFacadeImpl.addToCart` creates a cart with `uniqueShoppingCartCode`.
2. `modifyCart` loads the cart with `getCartModel` and applies the change.
3. Delete: `removeShoppingCartItem`, `ShoppingCartServiceImpl.deleteShoppingCartItem`, `saveOrUpdate`.
4. Promo: `ShoppingCartServiceImpl.getByCode`, `SalesManagerEntityServiceImpl.save`.
5. `ReadableShoppingCartMapper.convert` builds the reply.

- **Writes:** SHOPPING_CART, SHOPPING_CART_ITEM, SHOPPING_CART_ATTR_ITEM. **Reads:** PRODUCT, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT.
- **Outside:** none.
- **Failure:** `ServiceRuntimeException` or `ResourceNotFoundException` becomes a 400 or 404 JSON error.

## Shipping quote
**Summary.** Prices delivery for a cart. Persists the quote, so it is not read-only.

- **Trigger:** `POST /api/v1/cart/{code}/shipping`, `OrderShippingApi.shipping`; `GET /api/v1/auth/cart/{code}/shipping` for logged-in users.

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
2. `CountryServiceImpl.getByCode` (cached) resolves the country.
3. `OrderFacadeImpl.getShippingQuote` calls `ShoppingCartServiceImpl.createShippingProduct` and `ShippingServiceImpl.getShippingQuote`.
4. `ShippingQuoteModule` implementations compute options (6 exist).
5. `OrderFacadeImpl.getShippingSummary` and `ReadableShippingSummaryPopulator.populate` shape the reply.

- **Writes:** SHIPPING_QUOTE, MERCHANT_LOG, SHOPPING_CART*. **Reads:** COUNTRY, SHIPING_ORIGIN, MODULE_CONFIGURATION, MERCHANT_CONFIGURATION.
- **Outside:** carrier services for UPS and USPS (inferred).
- **Failure:** not visible; likely `ServiceException` mapped by `RestErrorHandler` (inferred).

## Payment initialisation
**Summary.** Asks the chosen payment provider to open a transaction for a cart.

- **Trigger:** `POST /api/v1/cart/{code}/payment/init`, `OrderPaymentApi.init`.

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
2. `PersistablePaymentPopulator.populate` reads the payment input.
3. `PaymentServiceImpl.initTransaction` uses `getPaymentModulesConfigured` and `getPaymentMethodByCode`.
4. `PaymentModule.initTransaction` runs in one of 7 implementations.
5. `SalesManagerEntityServiceImpl.save` stores the transaction.
6. `ReadableTransactionPopulator.populate` builds the reply.

- **Writes:** SM_TRANSACTION, SHOPPING_CART*. **Reads:** MERCHANT_CONFIGURATION, MODULE_CONFIGURATION, PRODUCT.
- **Outside:** the payment provider.
- **Failure:** not visible in the digest. Provider errors surface as exceptions from the module (inferred).

## Customer registration and login
**Summary.** Creates a shopper account and returns a JWT.

- **Trigger:** `POST /api/v1/customer/register`, `AuthenticateCustomerApi.register`; login is `POST /api/v1/customer/login`.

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

1. `CustomerFacadeImpl.checkIfUserExists` rejects duplicates.
2. `registerCustomer` calls `getCustomerModel`, then `CustomerServiceImpl.saveOrUpdate`. `CustomerPopulator` encodes the password.
3. `AuthenticationManager.authenticate` and `UserDetailsService.loadUserByUsername` run.
4. `JWTTokenUtil.generateToken` signs the token.

- **Writes:** CUSTOMER, CUSTOMER_ATTRIBUTE. **Reads:** COUNTRY, ZONE, LANGUAGE, SM_GROUP, CUSTOMER_OPTION. Login only reads.
- **Outside:** none.
- **Failure:** a bad login throws from `AuthenticationManager` (handler not shown).

## Create or update a product (admin)
**Summary.** Saves a product with descriptions, images, prices and relations in one call.

- **Trigger:** `POST /api/v1/private/product`, `PUT /api/v1/private/product/{id}`; v2 is `POST /api/v2/private/product`.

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

1. `ProductCommonFacadeImpl.saveProduct` loads existing data via `SalesManagerEntityService.getById`.
2. `PersistableProductMapper.merge` maps the request onto the entity.
3. `ProductServiceImpl.saveProduct` persists it.
4. A product event is published; `IndexProductEventListener.productOfEvent` reloads the product for search indexing (inferred wiring).

- **Writes:** PRODUCT, PRODUCT_DESCRIPTION, PRODUCT_AVAILABILITY, PRODUCT_PRICE, PRODUCT_ATTRIBUTE, PRODUCT_VARIANT, PRODUCT_IMAGE and more. **Reads:** CATEGORY, MANUFACTURER, PRODUCT_TYPE, LANGUAGE.
- **Outside:** search index.
- **Failure:** `productOfEvent` wraps errors in `RuntimeException`. If the product is missing it prints "Product not loaded".

## Delete a category or product
**Summary.** Destructive. Deletes cascade to many tables.

- **Trigger:** `DELETE /api/v1/private/category/{id}`; `DELETE /api/v1/private/product/{id}`.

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

1. Category: `UserFacadeImpl.authenticatedUser`, then `authorizedGroup`.
2. `CategoryFacadeImpl.deleteCategory` loads the category (`getOne`) and deletes it.
3. Product: `ProductCommonFacadeImpl.deleteProduct` calls `getById`, then `SalesManagerEntityService.delete`.
4. `SalesManagerEntityServiceImpl.delete` calls `repository.delete(entity)`; JPA cascades do the rest.

- **Writes:** category delete touches CATEGORY, PRODUCT, PRODUCT_PRICE, PRODUCT_REVIEW, PRODUCT_IMAGE and more. Product delete touches the same PRODUCT_* tables.
- **Outside:** stored image files are not mentioned in this flow.
- **Failure:** not visible.

## Update order status (admin)
**Summary.** Moves an order to a new status and records history.

- **Trigger:** `PUT /api/v1/private/orders/{id}/status`, `OrderApi.updateOrderStatus`.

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

1. `AuthorizationUtils.authenticatedUser`, then `authorizeUser`.
2. `OrderServiceImpl.getOrder` loads the order.
3. `OrderFacadeImpl.updateOrderStatus` builds a message with `LabelUtils.getMessage`.
4. It sets `OrderStatusHistory.setCustomerNotified(0)`.
5. `OrderServiceImpl.addOrderStatusHistory` saves it.

- **Writes:** ORDERS and child order tables. **Reads:** MERCHANT_STORE, USERS.
- **Outside:** the e-mail helper `EmailTemplatesUtils.sendUpdateOrderStatusEmail` exists but is not in this tree.
- **Failure:** `ServiceException.printStackTrace` appears in this tree. The error is probably printed, not returned (inferred).

## Configure a payment module
**Summary.** Stores a merchant's payment provider keys, encrypted.

- **Trigger:** `POST /api/v1/private/modules/payment`, `PaymentApi.configure`.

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

1. `PaymentServiceImpl.getPaymentMethods` lists known modules.
2. `getPaymentModulesConfigured` reads current settings.
3. `savePaymentModuleConfiguration` calls `PaymentModule.validateModuleConfiguration`.
4. It decrypts old values (`EncryptionImpl.decrypt`) and parses them with `ConfigurationModulesLoader.loadIntegrationConfigurations`.
5. It sets key `PAYMENT_MODULES`, serialises, encrypts, and calls `MerchantConfigurationServiceImpl.saveOrUpdate`.

- **Writes:** MERCHANT_CONFIGURATION. **Reads:** MODULE_CONFIGURATION.
- **Outside:** none.
- **Failure:** the loader wraps any error in `ServiceException`.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
