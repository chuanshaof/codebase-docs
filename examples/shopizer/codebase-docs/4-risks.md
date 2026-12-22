# Risks, unused code, open questions
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [Top risks](#top-risks): what could break, and why, most serious first
2. [Questions for the previous team](#questions-for-the-previous-team): what the code cannot answer
3. [Where the code breaks its own pattern](#where-the-code-breaks-its-own-pattern): places that work unlike the rest: check them before you change them
4. [Possibly unused code (70 types, 91 methods)](#possibly-unused-code-70-types-91-methods): classes and methods nothing in the code calls
5. [Analysis gaps](#analysis-gaps): what this analysis could not see

## Top risks
1. **Capture, refund and authorize look empty** (`OrderPaymentApi.capturePayment`): The digest shows no project calls here or in `OrderPaymentApi.refundPayment`, so staff may believe money moved when nothing happened.
2. **Payment taken but order not saved** (`facade.OrderFacadeImpl.processOrder`): No transaction around the whole checkout is visible, so a late error could leave a charged customer without an order (inferred).
3. **Card details stored with orders** (`Order.creditCard`): The order entity contains a credit card object; if full numbers are stored, security and compliance duties follow (contents not visible).
4. **Deleting a category reaches its products** (`CategoryApi.delete`): This call may write product, price, stock and review tables, so one delete could remove or change many products.
5. **The error handler can itself fail** (`RestErrorHandler.handleServiceException`): It requires every exception to have a cause, so an error without one raises a `NullPointerException` and hides the real message.
6. **Delete endpoint outside the private URLs** (`ProductGroupApi.deleteGroup`): `DELETE /api/v1/products/group/{code}` lacks `/private/`, so it may be open to anyone if security rules rely on the URL (inferred).
7. **Failed status changes may look successful** (`facade.OrderFacadeImpl.updateOrderStatus`): A service error is only printed to the console, so staff may think an order moved on when it did not (inferred).
8. **Reading a cart can change it** (`ShoppingCartServiceImpl.getByCode`): Cart, total and shipping GET calls may write cart tables, so retries, parallel calls or read-only databases can cause surprises.
9. **Missing stock breaks product pages** (`ReadableProductPopulator.populate`): It handles an empty quantity in one line, then uses it unchecked in another, so one incomplete product fails the whole response.
10. **Two product APIs to keep in step** (`ProductApiV2.createV2`): Versions 1 and 2 write the same product tables through different code, so a fix in one can be missed in the other.

## Questions for the previous team
- How do staff capture and refund payments today, given that `OrderPaymentApi.capturePayment` and `OrderPaymentApi.refundPayment` show no logic?
- What exactly is stored in `Order.creditCard`: full card numbers, masked numbers or nothing?
- Which database profile, file storage and mail sender does production use?
- Which clients still call the version 1 product endpoints, and is there a date to retire them?
- Is `DELETE /api/v1/products/group/{code}` protected, although it is not under `/private/`?
- Usernames are unique per store: how does `CustomerServiceImpl.getByNick` pick the right customer when two stores share one?
- What does "tiles" mean in class and constant names, and is that code still used?
- Where is the encryption key for `EncryptionImpl` kept, and has it ever been changed?

## Where the code breaks its own pattern
Places that do not work like the rest of the code: check them before you change them.

| Where | What's odd |
|---|---|
| `ContentApi.addFolder` | Named "add" but mapped to `DELETE /api/v1/content/folder`, returns 201, and its body is empty. |
| `ShoppingCartApi.getByCode` | A GET request that may write the cart tables. |
| `ImagesController.printImage` | Comments show `size=small`, but the code only matches uppercase `SMALL`; lowercase returns the large image. |
| `ConfigurationModulesLoader.loadIntegrationConfigurations` | Reads `integrationOptions` only when `integrationKeys` is present, probably a copy-paste slip (inferred). |
| `ProductImageApi.deleteImage` | Calls the generic entity service directly, without a facade. |
| `ReadableProductPopulator` | The caller must set its services by hand, unlike the Spring-managed `ReadableProductMapper`. |
| `SystemRESTController` and `StoreContactRESTController` | Use `/services/...` URLs instead of the versioned `/api/...` ones. |
| `SearchToolsApi.contact` | The name says contact, but the endpoint is `POST /api/v1/private/system/search/index`. |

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
