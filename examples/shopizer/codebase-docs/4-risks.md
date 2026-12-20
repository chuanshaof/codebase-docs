# Risks, unused code, open questions
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [Top risks](#top-risks): what could break, and why, most serious first
2. [Questions for the previous team](#questions-for-the-previous-team): what the code cannot answer
3. [Where the code breaks its own pattern](#where-the-code-breaks-its-own-pattern): places that work unlike the rest: check them before you change them
4. [Possibly unused code (70 types, 91 methods)](#possibly-unused-code-70-types-91-methods): classes and methods nothing in the code calls
5. [Analysis gaps](#analysis-gaps): what this analysis could not see

## Top risks
1. **Error handler can fail on the error itself** (`RestErrorHandler.handleServiceException`): The generic handler calls `Objects.requireNonNull(exception.getCause())`, so any exception without a cause crashes the handler and loses the real error.
2. **Internal error details sent to clients** (`RestErrorHandler.handleServiceException`): The 500 and 400 handlers return the root cause message, which can expose SQL, class names or file paths to callers.
3. **Refund, capture and authorize may do nothing** (`OrderPaymentApi.refundPayment`): The digest shows no project calls for these three endpoints, so admins may believe money moved when it did not.
4. **Deleting a category deletes products** (`CategoryApi.delete`): Its data access lists writes to `PRODUCT`, `PRODUCT_PRICE`, `PRODUCT_REVIEW` and more, so one admin click may remove many products.
5. **Store boundaries checked unevenly** (`CatalogApi.createCatalog`): Some admin flows call `AuthorizationUtils.authorizeUser`, others show no store check; isolation then depends on security config not visible here.
6. **Read requests write to the database** (`ShoppingCartApi.getByCode`): GET cart, total and shipping calls write cart and quote tables, so retries, crawlers or caches can change data.
7. **Order status save errors swallowed** (`facade.OrderFacadeImpl.updateOrderStatus`): It calls `ServiceException.printStackTrace`, so a failed history save may still return success to the admin.
8. **Two routes on one URL** (`ProductApi.changeProductOrder`): It and `ProductApi.update` both map PATCH `/api/v1/private/product/{id}`; one may be unreachable or startup may fail.
9. **Product reads fail on incomplete data** (`ReadableProductPopulator.populate`): It calls `getProductQuantity().intValue()` and owner billing fields without null checks, so one bad row breaks product pages.
10. **Payment options parsed under the wrong check** (`ConfigurationModulesLoader.loadIntegrationConfigurations`): It reads `integrationOptions` when `integrationKeys` is present, so module options can be lost or cause class cast errors.

## Questions for the previous team
- What does "expedition" mean in `ShippingExpeditionApi`, compared with shipping configuration?
- Are `OrderPaymentApi.capturePayment`, `refundPayment` and `authorizePayment` meant to be unfinished, and how are refunds done today?
- Which file storage backend, mail sender and payment modules run in production?
- Which Spring profile and database run in production, and how is the schema created and migrated?
- How are store boundaries enforced for `/api/v1/private/` endpoints that never call `AuthorizationUtils`?
- Is the OpenSearch index required, and when should `SearchToolsApi.contact` be used to rebuild it?
- Do any clients still call the `/services/` endpoints in `SystemRESTController` and `StoreContactRESTController`?
- Is the v2 variant model replacing v1 options and attributes, and which one do current clients use?

## Where the code breaks its own pattern
Places that do not work like the rest of the code: check them before you change them.

| Where | What's odd |
|---|---|
| `ContentApi.addFolder` | Mapped to DELETE `/api/v1/content/folder`, answers 201 Created, and its body is empty. |
| `OrderPaymentApi` | `authorizePayment`, `capturePayment` and `refundPayment` show no project calls in the digest (inferred stubs). |
| `CustomerNewsletterApi` | `update` and `delete` show no project calls, so they probably do nothing (inferred). |
| `ProductApi` | `changeProductOrder` and `update` are both mapped to PATCH `/api/v1/private/product/{id}`. |
| `facade.OrderFacadeImpl` / `order.OrderFacadeImpl` | Two facades with one name; checkout calls both. |
| `MerchantStoreApi.validateUserPermission` | Hand-written store check; its own TODO says Spring Security should do it. |
| `SystemRESTController`, `StoreContactRESTController` | Older `/services/` URL scheme living beside `/api/v1`. |
| `ShoppingCartApi.getByCode` | A GET that writes cart tables, per the data access analysis. |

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
