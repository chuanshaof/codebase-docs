# Citation check

202 names cited by the model were checked against the code graph: 197 found, 5 not found. Not-found names are marked "(not found in code)" in the docs; check each one by hand. Library classes and prose are not checked.

| part | name | kind | found |
|---|---|---|---|
| README.md | `/api/v1/private/**` | path | **NO** |
| README.md | `/api/v2/private/**` | path | **NO** |
| README.md | `/api/v1/auth/**` | path | **NO** |
| README.md | `/admin/home.html` | path | **NO** |
| README.md | `UserAuthenticationSuccessHandler` | class | yes |
| README.md | `PaymentModule` | class | yes |
| README.md | `ShippingQuoteModule` | class | yes |
| README.md | `SearchServiceImpl` | class | yes |
| README.md | `shopizer` | config | yes |
| README.md | `ShopApplication.main` | member | yes |
| README.md | `sm-shop/src/main/resources/application.properties` | file | yes |
| README.md | `application-test.properties` | file | yes |
| README.md | `application.properties` | file | yes |
| README.md | `sm-shop/.../application/ShopApplication.java` | file | yes |
| README.md | `sm-shop/.../store/api/exception/RestErrorHandler.java` | file | yes |
| README.md | `sm-shop/.../utils/AuthorizationUtils.java` | file | yes |
| README.md | `sm-shop/.../store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java` | file | yes |
| README.md | `sm-shop/.../store/controller/order/facade/OrderFacadeImpl.java` | file | yes |
| README.md | `sm-core/.../services/common/generic/SalesManagerEntityServiceImpl.java` | file | yes |
| README.md | `sm-core/.../services/payments/PaymentServiceImpl.java` | file | yes |
| README.md | `sm-core-model/.../catalog/product/Product.java` | file | yes |
| architecture.md | `Product` | table | yes |
| architecture.md | `Order` | table | yes |
| architecture.md | `Customer` | table | yes |
| architecture.md | `MerchantStore` | table | yes |
| architecture.md | `ServiceException` | class | yes |
| architecture.md | `ShopApplication` | class | yes |
| architecture.md | `CategoryFacadeImpl` | class | yes |
| architecture.md | `ProductCommonFacadeImpl` | class | yes |
| architecture.md | `CategoryServiceImpl` | class | yes |
| architecture.md | `SalesManagerEntityServiceImpl` | class | yes |
| architecture.md | `ProductRepositoryImpl` | class | yes |
| architecture.md | `OrderRepositoryImpl` | class | yes |
| architecture.md | `ReadableCategoryMapper` | class | yes |
| architecture.md | `ReadableProductPopulator` | class | yes |
| architecture.md | `JWTTokenUtil` | class | yes |
| architecture.md | `AuthorizationUtils.authorizeUser` | member | yes |
| architecture.md | `UserFacadeImpl.authorizedGroup` | member | yes |
| architecture.md | `FilesController.downloadProduct` | member | yes |
| architecture.md | `ShoppingCartServiceImpl` | class | yes |
| architecture.md | `SalesManagerEntityServiceImpl.save` | member | yes |
| architecture.md | `saveAndFlush` | method | yes |
| architecture.md | `RestErrorHandler` | class | yes |
| architecture.md | `ErrorEntity` | class | yes |
| architecture.md | `CountryServiceImpl.getByCode` | member | yes |
| architecture.md | `LanguageServiceImpl.getByCode` | member | yes |
| architecture.md | `CacheUtils` | class | yes |
| architecture.md | `CacheApi` | class | yes |
| architecture.md | `FileNameUtils.validFileName` | member | yes |
| architecture.md | `ProductImageServiceImpl` | class | yes |
| architecture.md | `PublishProductAspect` | class | yes |
| architecture.md | `IndexProductEventListener` | class | yes |
| architecture.md | `EmailTemplatesUtils` | class | yes |
| architecture.md | `OrderFacadeImpl.notify` | member | yes |
| architecture.md | `facade.OrderFacadeImpl` | class | yes |
| architecture.md | `order.OrderFacadeImpl` | class | yes |
| architecture.md | `facade.CustomerFacadeImpl` | class | yes |
| architecture.md | `customer.CustomerFacadeImpl` | class | yes |
| architecture.md | `ProductApi` | class | yes |
| architecture.md | `ProductApiV2` | class | yes |
| architecture.md | `SalesManagerEntityService.getById` | member | yes |
| architecture.md | `ProductApi.delete` | member | yes |
| architecture.md | `ProductImageApi.deleteImage` | member | yes |
| architecture.md | `ProductManufacturerApi.delete` | member | yes |
| architecture.md | `OrderApi.checkout` | member | yes |
| architecture.md | `CustomerServiceImpl.getByNick` | member | yes |
| architecture.md | `FilesController` | class | yes |
| architecture.md | `ImagesController` | class | yes |
| architecture.md | `/static/**` | path | **NO** |
| architecture.md | `/api` | path | yes |
| architecture.md | `ContentApi.addFolder` | member | yes |
| architecture.md | `SalesManagerEntityServiceImpl.create` | member | yes |
| architecture.md | `save` | method | yes |
| architecture.md | `create` | method | yes |
| flows.md | `POST /api/v1/cart/{code}/checkout` | path | yes |
| flows.md | `OrderApi.checkout` | member | yes |
| flows.md | `POST /api/v1/auth/cart/{code}/checkout` | path | yes |
| flows.md | `CustomerServiceImpl.getByNick` | member | yes |
| flows.md | `ShoppingCartServiceImpl.getByCode` | member | yes |
| flows.md | `CredentialsServiceImpl.validateCredentials` | member | yes |
| flows.md | `CustomerFacadeImpl.populateCustomerModel` | member | yes |
| flows.md | `CustomerServiceImpl.saveOrUpdate` | member | yes |
| flows.md | `OrderFacadeImpl.processOrder` | member | yes |
| flows.md | `ShippingQuoteServiceImpl.getShippingSummary` | member | yes |
| flows.md | `OrderServiceImpl.caculateOrderTotal` | member | yes |
| flows.md | `OrderServiceImpl.processOrder` | member | yes |
| flows.md | `ShoppingCartFacadeImpl.saveOrUpdateShoppingCart` | member | yes |
| flows.md | `OrderFacadeImpl.notify` | member | yes |
| flows.md | `order.OrderFacadeImpl.orderConfirmation` | member | yes |
| flows.md | `RestErrorHandler` | class | yes |
| flows.md | `POST /api/v1/cart` | path | yes |
| flows.md | `PUT /api/v1/cart/{code}` | path | yes |
| flows.md | `DELETE /api/v1/cart/{code}/product/{sku}` | path | yes |
| flows.md | `POST /api/v1/cart/{code}/promo/{promo}` | path | yes |
| flows.md | `ShoppingCartFacadeImpl.addToCart` | member | yes |
| flows.md | `uniqueShoppingCartCode` | method | yes |
| flows.md | `modifyCart` | method | yes |
| flows.md | `getCartModel` | method | yes |
| flows.md | `removeShoppingCartItem` | method | yes |
| flows.md | `ShoppingCartServiceImpl.deleteShoppingCartItem` | member | yes |
| flows.md | `saveOrUpdate` | method | yes |
| flows.md | `SalesManagerEntityServiceImpl.save` | member | yes |
| flows.md | `ReadableShoppingCartMapper.convert` | member | yes |
| flows.md | `ServiceRuntimeException` | class | yes |
| flows.md | `ResourceNotFoundException` | class | yes |
| flows.md | `POST /api/v1/cart/{code}/shipping` | path | yes |
| flows.md | `OrderShippingApi.shipping` | member | yes |
| flows.md | `GET /api/v1/auth/cart/{code}/shipping` | path | yes |
| flows.md | `ShoppingCartFacadeImpl.getShoppingCartModel` | member | yes |
| flows.md | `CountryServiceImpl.getByCode` | member | yes |
| flows.md | `OrderFacadeImpl.getShippingQuote` | member | yes |
| flows.md | `ShoppingCartServiceImpl.createShippingProduct` | member | yes |
| flows.md | `ShippingServiceImpl.getShippingQuote` | member | yes |
| flows.md | `ShippingQuoteModule` | class | yes |
| flows.md | `OrderFacadeImpl.getShippingSummary` | member | yes |
| flows.md | `ReadableShippingSummaryPopulator.populate` | member | yes |
| flows.md | `ServiceException` | class | yes |
| flows.md | `POST /api/v1/cart/{code}/payment/init` | path | yes |
| flows.md | `OrderPaymentApi.init` | member | yes |
| flows.md | `PersistablePaymentPopulator.populate` | member | yes |
| flows.md | `PaymentServiceImpl.initTransaction` | member | yes |
| flows.md | `getPaymentModulesConfigured` | method | yes |
| flows.md | `getPaymentMethodByCode` | method | yes |
| flows.md | `PaymentModule.initTransaction` | member | yes |
| flows.md | `ReadableTransactionPopulator.populate` | member | yes |
| flows.md | `POST /api/v1/customer/register` | path | yes |
| flows.md | `AuthenticateCustomerApi.register` | member | yes |
| flows.md | `POST /api/v1/customer/login` | path | yes |
| flows.md | `CustomerFacadeImpl.checkIfUserExists` | member | yes |
| flows.md | `registerCustomer` | method | yes |
| flows.md | `getCustomerModel` | method | yes |
| flows.md | `CustomerPopulator` | class | yes |
| flows.md | `JWTTokenUtil.generateToken` | member | yes |
| flows.md | `POST /api/v1/private/product` | path | yes |
| flows.md | `PUT /api/v1/private/product/{id}` | path | yes |
| flows.md | `POST /api/v2/private/product` | path | yes |
| flows.md | `ProductCommonFacadeImpl.saveProduct` | member | yes |
| flows.md | `SalesManagerEntityService.getById` | member | yes |
| flows.md | `PersistableProductMapper.merge` | member | yes |
| flows.md | `ProductServiceImpl.saveProduct` | member | yes |
| flows.md | `IndexProductEventListener.productOfEvent` | member | yes |
| flows.md | `productOfEvent` | method | yes |
| flows.md | `DELETE /api/v1/private/category/{id}` | path | yes |
| flows.md | `DELETE /api/v1/private/product/{id}` | path | yes |
| flows.md | `UserFacadeImpl.authenticatedUser` | member | yes |
| flows.md | `authorizedGroup` | method | yes |
| flows.md | `CategoryFacadeImpl.deleteCategory` | member | yes |
| flows.md | `getOne` | method | yes |
| flows.md | `ProductCommonFacadeImpl.deleteProduct` | member | yes |
| flows.md | `getById` | method | yes |
| flows.md | `SalesManagerEntityService.delete` | member | yes |
| flows.md | `SalesManagerEntityServiceImpl.delete` | member | yes |
| flows.md | `PUT /api/v1/private/orders/{id}/status` | path | yes |
| flows.md | `OrderApi.updateOrderStatus` | member | yes |
| flows.md | `AuthorizationUtils.authenticatedUser` | member | yes |
| flows.md | `authorizeUser` | method | yes |
| flows.md | `OrderServiceImpl.getOrder` | member | yes |
| flows.md | `OrderFacadeImpl.updateOrderStatus` | member | yes |
| flows.md | `LabelUtils.getMessage` | member | yes |
| flows.md | `OrderServiceImpl.addOrderStatusHistory` | member | yes |
| flows.md | `EmailTemplatesUtils.sendUpdateOrderStatusEmail` | member | yes |
| flows.md | `ServiceException.printStackTrace` | member | yes |
| flows.md | `POST /api/v1/private/modules/payment` | path | yes |
| flows.md | `PaymentApi.configure` | member | yes |
| flows.md | `PaymentServiceImpl.getPaymentMethods` | member | yes |
| flows.md | `savePaymentModuleConfiguration` | method | yes |
| flows.md | `PaymentModule.validateModuleConfiguration` | member | yes |
| flows.md | `EncryptionImpl.decrypt` | member | yes |
| flows.md | `ConfigurationModulesLoader.loadIntegrationConfigurations` | member | yes |
| flows.md | `PAYMENT_MODULES` | constant | yes |
| flows.md | `MerchantConfigurationServiceImpl.saveOrUpdate` | member | yes |
| risks.md | `OrderFacadeImpl.processOrder` | member | yes |
| risks.md | `OrderServiceImpl.processOrder` | member | yes |
| risks.md | `MerchantStoreApi.validateUserPermission` | member | yes |
| risks.md | `SalesManagerEntityService.getById` | member | yes |
| risks.md | `ProductApi.delete` | member | yes |
| risks.md | `ProductManufacturerApi.delete` | member | yes |
| risks.md | `ProductImageApi.deleteImage` | member | yes |
| risks.md | `ServiceRuntimeException` | class | yes |
| risks.md | `getCause()` | method | yes |
| risks.md | `CategoryApi.delete` | member | yes |
| risks.md | `SalesManagerEntityServiceImpl.delete` | member | yes |
| risks.md | `repository.delete` | call | yes |
| risks.md | `PaymentServiceImpl.savePaymentModuleConfiguration` | member | yes |
| risks.md | `EncryptionImpl` | class | yes |
| risks.md | `ConfigurationModulesLoader.loadIntegrationConfigurations` | member | yes |
| risks.md | `GET /api/v1/cart/{code}` | path | yes |
| risks.md | `.../total` | path | yes |
| risks.md | `.../shipping` | path | yes |
| risks.md | `OrderPaymentApi.authorizePayment` | member | yes |
| risks.md | `capturePayment` | method | yes |
| risks.md | `refundPayment` | method | yes |
| risks.md | `ContentApi.addFolder` | member | yes |
| risks.md | `ContentApi.updatePage` | member | yes |
| risks.md | `PUT /content/{id}` | path | yes |
| risks.md | `ReadableProductPopulator.populate` | member | yes |
| risks.md | `getProductQuantity()` | method | yes |
| risks.md | `ConversionException` | class | yes |
| risks.md | `PATCH /api/v1/private/product/{id}` | path | yes |
| risks.md | `changeProductOrder` | method | yes |
| risks.md | `update` | method | yes |
| controllers | `/error` | path | yes |
