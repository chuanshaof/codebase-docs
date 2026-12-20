# Risks, unused code, open questions
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Ranked by impact. Several depend on analysis gaps: 119 flows and 58 data-access entries were cut, and DI or security config is not visible.

1. **Deleting a category may delete products.** `CategoryApi.delete` → `CategoryFacadeImpl.deleteCategory` writes `PRODUCT`, `PRODUCT_PRICE`, `PRODUCT_REVIEW` and more. A cascade on the category-product link could remove catalog data. Verify the JPA cascade before any admin deletes a category.

2. **Store isolation is checked by hand, and not everywhere.** `AuthorizationUtils.authorizeUser` and `MerchantStoreApi.validateUserPermission` check store access. Many private writes show no such call, e.g. `ProductApi.create`, `ContentApi.createPage`, `CatalogApi.createCatalog`. An admin of store A might edit store B (inferred; depends on unseen security config).

3. **The error handler can itself throw.** `RestErrorHandler.handleServiceException(Exception)` calls `Objects.requireNonNull(exception.getCause())`. An exception without a cause throws inside the handler. The `ServiceRuntimeException` handler dereferences `getCause()` without a null check too. Clients then get no JSON error body (inferred).

4. **Payment capture, refund and authorize do nothing visible.** `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` make no project calls. `PaymentServiceImpl.processCapturePayment` and `processRefund` exist but are not reached. Admins may believe money moved when it did not.

5. **GET requests write data.** `ShoppingCartApi.getByCode`, `OrderTotalApi.calculateTotal` and `OrderShippingApi.shipping` (GET) write cart, `SHIPPING_QUOTE` and `MERCHANT_LOG` rows. `ShoppingCartServiceImpl.getByCode` calls `delete`. Retries, prefetching or caches can change carts unexpectedly.

6. **Order status errors are swallowed.** `facade.OrderFacadeImpl.updateOrderStatus` catches `ServiceException` and calls `printStackTrace`. The history row may not be saved while the API reports success.

7. **Product reads crash on incomplete data.** `ReadableProductPopulator.populate` unboxes `availability.getProductQuantity()` after treating it as nullable. It reads owner billing country and zone without null checks. Any failure becomes `ConversionException` and fails the whole product response.

8. **Module config parsing bug.** `ConfigurationModulesLoader.loadIntegrationConfigurations` tests `integrationKeys != null` twice; the second guard should test `integrationOptions`. Options are dropped when keys are absent. All payment and shipping setups depend on this parser.

9. **Duplicate and dead mappings.** `PATCH /api/v1/private/product/{id}` maps to both `ProductApi.changeProductOrder` and `ProductApi.update`. `ContentApi.addFolder` sits on a DELETE with an empty body. `ConfigurationsApi` and newsletter update/delete have no project calls. Clients may hit stubs silently.

10. **Parallel code paths drift apart.** Two `OrderFacadeImpl`, two `CustomerFacadeImpl` and two `ShoppingCartFacadeImpl` classes exist, plus product APIs v1 and v2. A fix in one path misses the other. `PayPalExpressCheckoutPayment.initPaypalTransaction` and `PayPalRestPayment.getAccessToken` look unused, so PayPal support may be incomplete.

Also watch: `spring.main.allow-bean-definition-overriding` is set (value not shown), which hides bean conflicts. Async mail (`@Async notify`, `EmailTemplatesUtils.sendContactEmail`) fails silently.

## Questions for the previous team

1. Does deleting a category delete its products, or only unlink them?
2. Where is store-level access enforced for `/api/v1/private/**` writes that skip `AuthorizationUtils`?
3. Are capture, refund and authorize in `OrderPaymentApi` intentionally unfinished? How are payments captured today?
4. Which payment and shipping modules run in production, and which are dead?
5. Where does the `EncryptionImpl` key live, and how is it rotated?
6. Which file storage backend (S3, GCP, local, Infinispan) and mail sender (SES or SMTP) does production use?
7. Which actuator endpoints are exposed (`management.endpoints.web.exposure.include`), and are they protected?
8. Are v1 product endpoints still used by any client, or can they be retired for v2?

## Possibly unused code (70 types, 91 methods)
No static references found. Check reflection, Spring wiring, templates and config before deleting.

- type `ProductAttributeEvent` (sm-core/src/main/java/com/salesmanager/core/business/configuration/events/products/ProductAttributeEvent.java)
- type `constants.Constants` (sm-core/src/main/java/com/salesmanager/core/business/constants/Constants.java)
- type `ShippingConstants` (sm-core/src/main/java/com/salesmanager/core/business/constants/ShippingConstants.java)
- type `SystemConstants` (sm-core/src/main/java/com/salesmanager/core/business/constants/SystemConstants.java)
- type `ContentImageGet` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ContentImageGet.java)
- type `ContentImageRemove` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ContentImageRemove.java)
- type `ImagePut` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/ImagePut.java)
- type `GCPDownloadsManagerImpl` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/gcp/GCPDownloadsManagerImpl.java)
- type `ShippingDistancePreProcessorImpl` (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/ShippingDistancePreProcessorImpl.java)
- type `MarketPlaceService` (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/marketplace/MarketPlaceService.java)
- type `ZoneTransient` (sm-core/src/main/java/com/salesmanager/core/business/services/reference/zone/ZoneTransient.java)
- type `EntityPopulator` (sm-core/src/main/java/com/salesmanager/core/business/utils/EntityPopulator.java)
- type `ProductUtils` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductUtils.java)
- type `ProductQueryBuilder` (sm-core/src/main/java/com/salesmanager/core/business/utils/query/ProductQueryBuilder.java)
- type `SchemaConstant` (sm-core-model/src/main/java/com/salesmanager/core/constants/SchemaConstant.java)
- type `ProductOptionType` (sm-core-model/src/main/java/com/salesmanager/core/model/catalog/product/attribute/ProductOptionType.java)
- type `CustomerOptionType` (sm-core-model/src/main/java/com/salesmanager/core/model/customer/attribute/CustomerOptionType.java)
- type `BasicPayment` (sm-core-model/src/main/java/com/salesmanager/core/model/payments/BasicPayment.java)
- type `Secrets` (sm-core-model/src/main/java/com/salesmanager/core/model/security/Secrets.java)
- type `system.Module` (sm-core-model/src/main/java/com/salesmanager/core/model/system/Module.java)
- type `constants.Constants` (sm-core-modules/src/main/java/com/salesmanager/core/modules/constants/Constants.java)
- type `UserServicesImpl` (sm-shop/src/main/java/com/salesmanager/shop/admin/security/UserServicesImpl.java)
- type `ApplicationConstants` (sm-shop/src/main/java/com/salesmanager/shop/constants/ApplicationConstants.java)
- type `constants.Constants` (sm-shop/src/main/java/com/salesmanager/shop/constants/Constants.java)
- type `EmailConstants` (sm-shop/src/main/java/com/salesmanager/shop/constants/EmailConstants.java)
- type `InitData` (sm-shop/src/main/java/com/salesmanager/shop/init/data/InitData.java)
- type `SearchProductList` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/SearchProductList.java)
- type `ReadableCatalogList` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/catalog/ReadableCatalogList.java)
- type `ReadableCategoryName` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/category/ReadableCategoryName.java)
- type `ProductPriceRequest` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ProductPriceRequest.java)
- type `ReadableProductName` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/ReadableProductName.java)
- type `RelatedProduct` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/RelatedProduct.java)
- type `ProductAttributeValueDescription` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/ProductAttributeValueDescription.java)
- type `PersistableProductOptionValueEntity` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/attribute/api/PersistableProductOptionValueEntity.java)
- type `ReadableInventoryList` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/inventory/ReadableInventoryList.java)
- type `ContentSettings` (sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ContentSettings.java)
- type `PersistableContent` (sm-shop-model/src/main/java/com/salesmanager/shop/model/content/PersistableContent.java)
- type `ReadableContent` (sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ReadableContent.java)
- type `ReadableContentObject` (sm-shop-model/src/main/java/com/salesmanager/shop/model/content/ReadableContentObject.java)
- type `AnonymousCustomer` (sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/AnonymousCustomer.java)
- type `CustomerPassword` (sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/CustomerPassword.java)
- type `SecuredShopPersistableCustomer` (sm-shop-model/src/main/java/com/salesmanager/shop/model/customer/SecuredShopPersistableCustomer.java)
- type `ReadableEntity` (sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ReadableEntity.java)
- type `ServiceEntity` (sm-shop-model/src/main/java/com/salesmanager/shop/model/entity/ServiceEntity.java)
- type `PageInformation` (sm-shop/src/main/java/com/salesmanager/shop/model/shop/PageInformation.java)
- type `ReadableTaxRateFull` (sm-shop-model/src/main/java/com/salesmanager/shop/model/tax/ReadableTaxRateFull.java)
- type `CustomerOptionPopulator` (sm-shop/src/main/java/com/salesmanager/shop/populator/customer/CustomerOptionPopulator.java)
- type `ReadableCustomerOptionPopulator` (sm-shop/src/main/java/com/salesmanager/shop/populator/customer/ReadableCustomerOptionPopulator.java)
- type `ControllerConstants` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Tiles` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Tiles.Checkout` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Tiles.Error` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Tiles.Items` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Tiles.Merchant` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Tiles.Pages` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Tiles.Search` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Views` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Views.Controllers` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ControllerConstants.Views.Controllers.Registration` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/ControllerConstants.java)
- type `ShippingModuleConfigurationFacade` (sm-shop-model/src/main/java/com/salesmanager/shop/store/controller/shipping/facade/ShippingModuleConfigurationFacade.java)
- type `AbstractConfigurationFacadeImpl` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/configuration/AbstractConfigurationFacadeImpl.java)
- type `Attribute` (sm-shop/src/main/java/com/salesmanager/shop/store/model/catalog/Attribute.java)
- type `QueryFilter` (sm-shop/src/main/java/com/salesmanager/shop/store/model/filter/QueryFilter.java)
- type `AppConfiguration` (sm-shop/src/main/java/com/salesmanager/shop/utils/AppConfiguration.java)
- type `CaptchaRequestUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/CaptchaRequestUtils.java)
- type `MerchantUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/MerchantUtils.java)
- type `TokenizeTool` (sm-shop/src/main/java/com/salesmanager/shop/utils/TokenizeTool.java)
- type `UserUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/UserUtils.java)
- type `WebApplicationCacheUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/WebApplicationCacheUtils.java)
- type `validation.EnumValidator` (sm-shop-model/src/main/java/com/salesmanager/shop/validation/EnumValidator.java)
- method `DroolsBeanFactory.getDrlFromExcel` (sm-core/src/main/java/com/salesmanager/core/business/configuration/DroolsBeanFactory.java:101)
- method `infinispan.CmsStaticContentFileManagerImpl.getFolder` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/infinispan/CmsStaticContentFileManagerImpl.java:365)
- method `infinispan.CmsStaticContentFileManagerImpl.stopFileManager` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/content/infinispan/CmsStaticContentFileManagerImpl.java:55)
- method `S3ProductContentFileManager.getName` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/aws/S3ProductContentFileManager.java:334)
- method `infinispan.CmsImageFileManagerImpl.stopFileManager` (sm-core/src/main/java/com/salesmanager/core/business/modules/cms/product/infinispan/CmsImageFileManagerImpl.java:63)
- method `PayPalExpressCheckoutPayment.initPaypalTransaction` (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/PayPalExpressCheckoutPayment.java:149)
- method `PayPalRestPayment.getAccessToken` (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/payment/impl/PayPalRestPayment.java:230)
- method `UPSParsedElements.addOption` (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/UPSShippingQuote.java:652)
- method `USPSParsedElements.addOption` (sm-core/src/main/java/com/salesmanager/core/business/modules/integration/shipping/impl/USPSShippingQuote.java:704)
- method `MerchantLogRepository.findByStore` (sm-core/src/main/java/com/salesmanager/core/business/repositories/system/MerchantLogRepository.java:12)
- method `GroupRepository.findById` (sm-core/src/main/java/com/salesmanager/core/business/repositories/user/GroupRepository.java:15)
- method `ProductImageServiceImpl.addProductImageDescription` (sm-core/src/main/java/com/salesmanager/core/business/services/catalog/product/image/ProductImageServiceImpl.java:118)
- method `ZonesLoader.loadFileContent` (sm-core/src/main/java/com/salesmanager/core/business/services/reference/loader/ZonesLoader.java:139)
- method `CacheUtils.getCacheKeys` (sm-core/src/main/java/com/salesmanager/core/business/utils/CacheUtils.java:52)
- method `CacheUtils.shutDownCache` (sm-core/src/main/java/com/salesmanager/core/business/utils/CacheUtils.java:80)
- method `ProductImageCropUtils.getCroppedImage` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageCropUtils.java:155)
- method `ProductImageSizeUtils.resize` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageSizeUtils.java:30)
- method `ProductImageSizeUtils.resizeWithHint` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductImageSizeUtils.java:59)
- method `ProductPriceUtils.getFinalPrice` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:180)
- method `ProductPriceUtils.getFormatedAmountWithCurrency` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:372)
- method `ProductPriceUtils.getFormatedAmountWithCurrency` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:400)
- method `ProductPriceUtils.getOrderProductTotalPrice` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:496)
- method `ProductPriceUtils.getPrice` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:62)
- method `ProductPriceUtils.hasDiscount` (sm-core/src/main/java/com/salesmanager/core/business/utils/ProductPriceUtils.java:510)
- method `SecurityGroupsBuilder.addPermission` (sm-core/src/main/java/com/salesmanager/core/business/utils/SecurityGroupsBuilder.java:51)
- method `AjaxResponse.addDataEntry` (sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxResponse.java:41)
- method `AjaxResponse.addEntry` (sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxResponse.java:45)
- method `AjaxResponse.addValidationMessage` (sm-core/src/main/java/com/salesmanager/core/business/utils/ajax/AjaxResponse.java:59)
- method `UserConnectionPK.equals` (sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnectionPK.java:48)
- method `UserConnectionPK.hashCode` (sm-core-model/src/main/java/com/salesmanager/core/model/customer/connection/UserConnectionPK.java:59)
- method `SalesManagerEntity.compareTo` (sm-core-model/src/main/java/com/salesmanager/core/model/generic/SalesManagerEntity.java:85)
- method `shoppingcart.ShoppingCartItem.removeAttributes` (sm-core-model/src/main/java/com/salesmanager/core/model/shoppingcart/ShoppingCartItem.java:193)
- method `DocumentationConfiguration.securitySchemes` (sm-shop/src/main/java/com/salesmanager/shop/application/config/DocumentationConfiguration.java:106)
- method `CorsFilter.preHandle` (sm-shop/src/main/java/com/salesmanager/shop/filter/CorsFilter.java:26)
- method `XssHttpServletRequestWrapper.getParameterValues` (sm-shop/src/main/java/com/salesmanager/shop/filter/XssHttpServletRequestWrapper.java:31)
- method `ReadableCategoryMapper.convertDescription` (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/ReadableCategoryMapper.java:62)
- method `PersistableProductVariantGroupMapper.instance` (sm-shop/src/main/java/com/salesmanager/shop/mapper/catalog/product/PersistableProductVariantGroupMapper.java:71)
- method `PersistableProductVariantGroup.setproductVariants` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variantGroup/PersistableProductVariantGroup.java:15)
- method `ReadableProductVariantGroup.getproductVariants` (sm-shop-model/src/main/java/com/salesmanager/shop/model/catalog/product/product/variantGroup/ReadableProductVariantGroup.java:16)
- method `ReadableProductPopulator.createAttribute` (sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableProductPopulator.java:630)
- method `ReadableProductPopulator.getimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/populator/catalog/ReadableProductPopulator.java:63)
- method `ReadableOrderProductPopulator.getimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/populator/order/ReadableOrderProductPopulator.java:43)
- method `ShoppingCartDataPopulator.getimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/populator/shoppingCart/ShoppingCartDataPopulator.java:55)
- method `CatalogApi.catalogFilter` (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/catalog/CatalogApi.java:204)
- method `ContentAdministrationApi.convertToFolder` (sm-shop/src/main/java/com/salesmanager/shop/store/api/v1/content/ContentAdministrationApi.java:251)
- method `AbstractController.calculatePaginaionData` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/AbstractController.java:51)
- method `AbstractController.createPaginaionData` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/AbstractController.java:44)
- method `AbstractController.getLanguage` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/AbstractController.java:40)
- method `AbstractController.removeAttribute` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/AbstractController.java:36)
- method `SearchFacadeImpl.convertCategoryToReadableCategory` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/search/facade/SearchFacadeImpl.java:145)
- method `SearchFacadeImpl.convertProductToReadableProduct` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/search/facade/SearchFacadeImpl.java:161)
- method `SearchFacadeImpl.getCategoryFacets` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/search/facade/SearchFacadeImpl.java:118)
- method `facade.ShoppingCartFacadeImpl.getShoppingCartData` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:482)
- method `facade.ShoppingCartFacadeImpl.getShoppingCartData` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:699)
- method `facade.ShoppingCartFacadeImpl.removeCartItem` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:550)
- method `facade.ShoppingCartFacadeImpl.updateCartItem` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:583)
- method `facade.ShoppingCartFacadeImpl.updateCartItems` (sm-shop/src/main/java/com/salesmanager/shop/store/controller/shoppingCart/facade/ShoppingCartFacadeImpl.java:624)
- method `ContentFacadeImpl.convertContentToReadableLegacyContentBox` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/content/ContentFacadeImpl.java:598)
- method `ProductCommonFacadeImpl.updateProduct` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductCommonFacadeImpl.java:115)
- method `ProductFacadeImpl.updateProduct` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductFacadeImpl.java:64)
- method `ProductInventoryFacadeImpl.validateProductHasSameStore` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/product/ProductInventoryFacadeImpl.java:57)
- method `UserFacadeImpl.getByUserId` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:196)
- method `UserFacadeImpl.getByUserId` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:188)
- method `UserFacadeImpl.getByUserName` (sm-shop/src/main/java/com/salesmanager/shop/store/facade/user/UserFacadeImpl.java:180)
- method `AbstractCustomerServices.loadUserByUsername` (sm-shop/src/main/java/com/salesmanager/shop/store/security/AbstractCustomerServices.java:50)
- method `AbstractimageFilePath.buildProductPropertyImageFilePath` (sm-shop/src/main/java/com/salesmanager/shop/utils/AbstractimageFilePath.java:144)
- method `DateUtil.formatDateMonthString` (sm-shop/src/main/java/com/salesmanager/shop/utils/DateUtil.java:87)
- method `DateUtil.formatYear` (sm-shop/src/main/java/com/salesmanager/shop/utils/DateUtil.java:63)
- method `DateUtil.generateTimeStamp` (sm-shop/src/main/java/com/salesmanager/shop/utils/DateUtil.java:43)
- method `DateUtil.processPostedDates` (sm-shop/src/main/java/com/salesmanager/shop/utils/DateUtil.java:150)
- method `FilePathUtils.buildAdminDownloadProductFilePath` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:73)
- method `FilePathUtils.buildAdminUri` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:126)
- method `FilePathUtils.buildCategoryUrl` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:131)
- method `FilePathUtils.buildOrderDownloadProductFilePath` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:80)
- method `FilePathUtils.buildProductUrl` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:135)
- method `FilePathUtils.buildRelativeStoreUri` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:115)
- method `FilePathUtils.buildStaticFileAbsolutePath` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:89)
- method `FilePathUtils.buildStaticFilePath` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:66)
- method `FilePathUtils.buildStoreForwardedUri` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:204)
- method `FilePathUtils.getDomainName` (sm-shop/src/main/java/com/salesmanager/shop/utils/FilePathUtils.java:151)
- method `LanguageUtils.getRequestLanguage` (sm-shop/src/main/java/com/salesmanager/shop/utils/LanguageUtils.java:66)
- method `LocalImageFilePathUtils.buildLargeProductimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java:123)
- method `LocalImageFilePathUtils.buildManufacturerimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java:83)
- method `LocalImageFilePathUtils.buildProductPropertyimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java:146)
- method `LocalImageFilePathUtils.buildProductimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java:98)
- method `LocalImageFilePathUtils.buildProductimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java:111)
- method `LocalImageFilePathUtils.buildStaticimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java:50)
- method `LocalImageFilePathUtils.buildStaticimageUtils` (sm-shop/src/main/java/com/salesmanager/shop/utils/LocalImageFilePathUtils.java:66)
- method `SanitizeUtils.getSafeRequestParamString` (sm-shop/src/main/java/com/salesmanager/shop/utils/SanitizeUtils.java:64)
- method `ServiceRequestCriteriaBuilderUtils.buildRequest` (sm-shop/src/main/java/com/salesmanager/shop/utils/ServiceRequestCriteriaBuilderUtils.java:72)
- method `validation.FieldMatchValidator.initialize` (sm-shop-model/src/main/java/com/salesmanager/shop/validation/FieldMatchValidator.java:17)

## Change hotspots
Files changed most often recently. Many fix commits on one file usually mark fragile code.

_Not available: no commits in the period._

## Analysis gaps
- Call resolution 99%. Not visible: Spring wiring, reflection, AOP, XML config.
- Most common unresolved calls: `i.getId` x9, `urn.ebay.apis.eBLBaseComponents.CurrencyCodeType.fromValue` x9, `i.getId().longValue` x8, `desc.getLanguage` x8, `desc.getLanguage().getCode` x8, `desc.getLanguage().getCode().equals` x8, `d.getLanguage` x6, `group.getGroupName` x6
