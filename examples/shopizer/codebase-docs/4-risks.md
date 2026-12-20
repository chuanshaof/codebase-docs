# Risks, unused code, open questions
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [Top risks](#top-risks): what could break, and why, most serious first
2. [Questions for the previous team](#questions-for-the-previous-team): what the code cannot answer
3. [Where the code breaks its own pattern](#where-the-code-breaks-its-own-pattern): places that work unlike the rest: check them before you change them
4. [Possibly unused code (70 types, 91 methods)](#possibly-unused-code-70-types-91-methods): classes and methods nothing in the code calls
5. [Analysis gaps](#analysis-gaps): what this analysis could not see

## Top risks
1. **Reads that write or delete data** (`ShoppingCartServiceImpl.getByCode`): It calls `SalesManagerEntityServiceImpl.delete`; GET cart, total and shipping endpoints write cart and quote tables. Caching, retries or crawlers can change data.
2. **Error handler can crash itself** (`RestErrorHandler.handleServiceException`): The `Exception` handler calls `Objects.requireNonNull(exception.getCause())`; the `ServiceRuntimeException` handler dereferences a null cause. Errors without a cause then fail inside the handler.
3. **Payment endpoints with no visible logic** (`OrderPaymentApi.capturePayment`, `OrderPaymentApi.refundPayment`, `OrderPaymentApi.authorizePayment`): Their flows show no project calls. They may be stubs, so capture and refund may not work (inferred).
4. **Order and payment consistency unclear** (`facade.OrderFacadeImpl.processOrder`): Checkout writes 14 tables and calls a payment provider. No transaction boundary is visible, so partial orders or charges without orders are possible (inferred).
5. **Inconsistent staff authorization** (`ProductApi.create`, `MerchantStoreApi.validateUserPermission`): Some private endpoints call `AuthorizationUtils.authorizeUser`, others show no check. Whether Spring Security config covers them is an analysis gap (DI and config not visible).
6. **Order status errors swallowed** (`facade.OrderFacadeImpl.updateOrderStatus`): It calls `ServiceException.printStackTrace`, so a failed status update may return success to the admin.
7. **Category delete removes products** (`CategoryApi.delete`): Its writes include `PRODUCT`, `PRODUCT_PRICE` and other product tables. Deleting a category may delete its products through JPA cascades.
8. **Two handlers on one URL** (`ProductApi.changeProductOrder`, `ProductApi.update`): Both are mapped to PATCH /api/v1/private/product/{id}. Which one Spring picks depends on parameters; one may never run.
9. **Module options parsed under the wrong check** (`ConfigurationModulesLoader.loadIntegrationConfigurations`): It reads `integrationOptions` only when `integrationKeys` is present. Options saved without keys are lost silently.
10. **Duplicate facade classes** (`facade.CustomerFacadeImpl`, `customer.CustomerFacadeImpl`, `facade.OrderFacadeImpl`, `order.OrderFacadeImpl`): Same names in different packages do overlapping work. A fix in one copy can miss the other.

## Questions for the previous team
- Are `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` finished, or stubs?
- Which Spring Security rules protect `/api/v1/private/**`, and why do only some controllers call `AuthorizationUtils`?
- Why does `ShoppingCartServiceImpl.getByCode` delete data, and which data?
- Is checkout meant to be one transaction across order, payment and cart?
- Which payment, shipping and file storage modules are used in production?
- What is Drools used for, and where are its rule files?
- Which of the two `CustomerFacade`, `OrderFacade` and `ShoppingCartFacade` versions is current?
- Why is the root package called `salesmanager`, and what does "tiles" refer to?

## Where the code breaks its own pattern
Places that do not work like the rest of the code: check them before you change them.

| Where | What's odd |
|---|---|
| `ShoppingCartServiceImpl.getByCode` | Calls `SalesManagerEntityServiceImpl.delete`, so reading a cart can delete data. |
| `OrderShippingApi.shipping` | Is a GET that writes `SHIPPING_QUOTE` and `MERCHANT_LOG`. |
| `ProductImageApi`, `ProductApi.addProductToCategory` and `ProductManufacturerApi.delete` | Call services directly from the controller, skipping a facade. |
| `MerchantStoreApi.validateUserPermission` | Does its own store check; its comment says Spring Security should be used. |
| `CategoryApi` | Checks groups with `UserFacadeImpl.authorizedGroup`, while `ProductApi.create` shows no such call in its flow. |
| `ContentApi.addFolder` | Is mapped as DELETE and has an empty body. |
| `FilesController` and `ImagesController` | Serve bytes outside the `/api` tree and return placeholders instead of errors. |
| `SystemRESTController` and `StoreContactRESTController` | Use an older `/services` URL style. |

## Possibly unused code (70 types, 91 methods)
Nothing in the code calls them. Check reflection, Spring wiring, templates and config before deleting.

**`sm-shop`** (44 classes)

| class | unused |
|---|---|
| `AbstractConfigurationFacadeImpl` | whole class |
| `AbstractController` | `calculatePaginaionData`, `createPaginaionData`, `getLanguage`, `removeAttribute` |
| `AbstractCustomerServices` | `loadUserByUsername` |
| `AbstractimageFilePath` | `buildProductPropertyImageFilePath` |
| `AppConfiguration` | whole class |
| `ApplicationConstants` | whole class |
| `Attribute` | whole class |
| `CaptchaRequestUtils` | whole class |
| `CatalogApi` | `catalogFilter` |
| `ContentAdministrationApi` | `convertToFolder` |
| `ContentFacadeImpl` | `convertContentToReadableLegacyContentBox` |
| `ControllerConstants` | whole class (and the 10 classes inside it) |
| `CorsFilter` | `preHandle` |
| `CustomerOptionPopulator` | whole class |
| `DateUtil` | `formatDateMonthString`, `formatYear`, `generateTimeStamp`, `processPostedDates` |
| `DocumentationConfiguration` | `securitySchemes` |
| `EmailConstants` | whole class |
| `FilePathUtils` | `buildAdminDownloadProductFilePath`, `buildAdminUri`, `buildCategoryUrl`, `buildOrderDownloadProductFilePath`, `buildProductUrl`, `buildRelativeStoreUri`, `buildStaticFileAbsolutePath`, `buildStaticFilePath`, `buildStoreForwardedUri`, `getDomainName` |
| `InitData` | whole class |
| `LanguageUtils` | `getRequestLanguage` |
| `LocalImageFilePathUtils` | `buildLargeProductimageUtils`, `buildManufacturerimageUtils`, `buildProductPropertyimageUtils`, `buildProductimageUtils`, `buildStaticimageUtils` |
| `MerchantUtils` | whole class |
| `PageInformation` | whole class |
| `PersistableProductVariantGroupMapper` | `instance` |
| `ProductCommonFacadeImpl` | `updateProduct` |
| `ProductFacadeImpl` | `updateProduct` |
| `ProductInventoryFacadeImpl` | `validateProductHasSameStore` |
| `QueryFilter` | whole class |
| `ReadableCategoryMapper` | `convertDescription` |
| `ReadableCustomerOptionPopulator` | whole class |
| `ReadableOrderProductPopulator` | `getimageUtils` |
| `ReadableProductPopulator` | `createAttribute`, `getimageUtils` |
| `SanitizeUtils` | `getSafeRequestParamString` |
| `SearchFacadeImpl` | `convertCategoryToReadableCategory`, `convertProductToReadableProduct`, `getCategoryFacets` |
| `ServiceRequestCriteriaBuilderUtils` | `buildRequest` |
| `ShoppingCartDataPopulator` | `getimageUtils` |
| `TokenizeTool` | whole class |
| `UserFacadeImpl` | `getByUserId`, `getByUserName` |
| `UserServicesImpl` | whole class |
| `UserUtils` | whole class |
| `WebApplicationCacheUtils` | whole class |
| `XssHttpServletRequestWrapper` | `getParameterValues` |
| `constants.Constants` | whole class |
| `facade.ShoppingCartFacadeImpl` | `getShoppingCartData`, `removeCartItem`, `updateCartItem`, `updateCartItems` |

**`sm-core`** (32 classes)

| class | unused |
|---|---|
| `AjaxResponse` | `addDataEntry`, `addEntry`, `addValidationMessage` |
| `CacheUtils` | `getCacheKeys`, `shutDownCache` |
| `ContentImageGet` | whole class |
| `ContentImageRemove` | whole class |
| `DroolsBeanFactory` | `getDrlFromExcel` |
| `EntityPopulator` | whole class |
| `GCPDownloadsManagerImpl` | whole class |
| `GroupRepository` | `findById` |
| `ImagePut` | whole class |
| `MarketPlaceService` | whole class |
| `MerchantLogRepository` | `findByStore` |
| `PayPalExpressCheckoutPayment` | `initPaypalTransaction` |
| `PayPalRestPayment` | `getAccessToken` |
| `ProductAttributeEvent` | whole class |
| `ProductImageCropUtils` | `getCroppedImage` |
| `ProductImageServiceImpl` | `addProductImageDescription` |
| `ProductImageSizeUtils` | `resize`, `resizeWithHint` |
| `ProductPriceUtils` | `getFinalPrice`, `getFormatedAmountWithCurrency`, `getOrderProductTotalPrice`, `getPrice`, `hasDiscount` |
| `ProductQueryBuilder` | whole class |
| `ProductUtils` | whole class |
| `S3ProductContentFileManager` | `getName` |
| `SecurityGroupsBuilder` | `addPermission` |
| `ShippingConstants` | whole class |
| `ShippingDistancePreProcessorImpl` | whole class |
| `SystemConstants` | whole class |
| `UPSParsedElements` | `addOption` |
| `USPSParsedElements` | `addOption` |
| `ZoneTransient` | whole class |
| `ZonesLoader` | `loadFileContent` |
| `constants.Constants` | whole class |
| `infinispan.CmsImageFileManagerImpl` | `stopFileManager` |
| `infinispan.CmsStaticContentFileManagerImpl` | `getFolder`, `stopFileManager` |

**`sm-shop-model`** (24 classes)

| class | unused |
|---|---|
| `AnonymousCustomer` | whole class |
| `ContentSettings` | whole class |
| `CustomerPassword` | whole class |
| `PersistableContent` | whole class |
| `PersistableProductOptionValueEntity` | whole class |
| `PersistableProductVariantGroup` | `setproductVariants` |
| `ProductAttributeValueDescription` | whole class |
| `ProductPriceRequest` | whole class |
| `ReadableCatalogList` | whole class |
| `ReadableCategoryName` | whole class |
| `ReadableContent` | whole class |
| `ReadableContentObject` | whole class |
| `ReadableEntity` | whole class |
| `ReadableInventoryList` | whole class |
| `ReadableProductName` | whole class |
| `ReadableProductVariantGroup` | `getproductVariants` |
| `ReadableTaxRateFull` | whole class |
| `RelatedProduct` | whole class |
| `SearchProductList` | whole class |
| `SecuredShopPersistableCustomer` | whole class |
| `ServiceEntity` | whole class |
| `ShippingModuleConfigurationFacade` | whole class |
| `validation.EnumValidator` | whole class |
| `validation.FieldMatchValidator` | `initialize` |

**`sm-core-model`** (9 classes)

| class | unused |
|---|---|
| `BasicPayment` | whole class |
| `CustomerOptionType` | whole class |
| `ProductOptionType` | whole class |
| `SalesManagerEntity` | `compareTo` |
| `SchemaConstant` | whole class |
| `Secrets` | whole class |
| `UserConnectionPK` | `equals`, `hashCode` |
| `shoppingcart.ShoppingCartItem` | `removeAttributes` |
| `system.Module` | whole class |

**`sm-core-modules`** (1 class)

| class | unused |
|---|---|
| `constants.Constants` | whole class |

## Analysis gaps
- The analysis followed 99% of calls. It cannot see Spring wiring, reflection, AOP, XML config.
- Calls it could not follow, most common first: `i.getId` x9, `urn.ebay.apis.eBLBaseComponents.CurrencyCodeType.fromValue` x9, `i.getId().longValue` x8, `desc.getLanguage` x8, `desc.getLanguage().getCode` x8.
- No change hotspots: no commits in the last 12 months.
