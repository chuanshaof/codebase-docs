# Risks, unused code, open questions
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [Top risks](#top-risks): what could break, and why, most serious first
2. [Questions for the previous team](#questions-for-the-previous-team): what the code cannot answer
3. [Where the code breaks its own pattern](#where-the-code-breaks-its-own-pattern): places that work unlike the rest: check them before you change them
4. [Possibly unused code (70 types, 91 methods)](#possibly-unused-code-70-types-91-methods): classes and methods nothing in the code calls
5. [Analysis gaps](#analysis-gaps): what this analysis could not see

## Top risks
1. **Stock decremented on the wrong product** (`OrderServiceImpl.process`): It calls `productService.getById(orderProduct.getId())`, an order line id, so stock changes the wrong product or fails after payment.
2. **Payment taken before the order is saved** (`OrderServiceImpl.process`): `processPayment` runs first; later failures leave a charged customer without an order, and `OrderApi.checkout` hides the error.
3. **Tax basis and tax totals likely wrong** (`TaxServiceImpl.calculateTax`): It compares `name()` strings to enum values, so shipping-address basis never applies; consolidation discards the summed amount.
4. **Admin endpoints without visible authorization** (`ProductApi.create`, `CustomerApi.update`, `CustomerReviewApi.create`): Only some controllers check groups; protection then depends on security configuration the analysis did not show.
5. **Plaintext password sent by email** (`EmailTemplatesUtils.sendRegistrationEmail`): It puts `customer.getPassword()` into the email template tokens.
6. **Generic error handler can crash** (`RestErrorHandler.handleServiceException(Exception)`): `Objects.requireNonNull(exception.getCause())` throws for exceptions without a cause, hiding the original error.
7. **Deleting a category deletes products** (`CategoryServiceImpl.delete`): Products only in the deleted subtree are removed with images and reviews; the multi-category check reads the stale `product`.
8. **Admin self-edit check never matches** (`UserFacadeImpl.update`): `authenticatedUser.equals(adminName)` compares a String to a `User`, so the "own profile" store rule never runs.
9. **Order quantity limits swapped** (`PersistableInventoryMapper.merge`): Minimum is set from the maximum and maximum from the minimum, breaking order quantity rules.
10. **Endpoints that look real but do nothing** (`OrderPaymentApi.capturePayment`, `OrderPaymentApi.refundPayment`, `MarketPlaceApi.signup`, `ConfigurationsApi.create`): They return null or empty; clients may believe captures, refunds or signups happened.

## Questions for the previous team
- Is charging before saving the order intended, and how are failed checkouts refunded today?
- Which security configuration protects `/private` and `/auth` paths, and which groups should each endpoint require?
- Which file manager (S3, GCP, Infinispan, local) and mail sender run in production?
- Which facade package is canonical: `store.controller.*.facade` or `store.facade.*`?
- Are capture, authorize and refund handled elsewhere, or still to be built?
- Is the v1 product API being retired in favour of v2 and variants?
- What does "salesmanager" refer to, and what does the `retailer` store flag mean?
- Where is `ORDER_EMAIL_API` set, and is it enabled in production?

## Where the code breaks its own pattern
Places that do not work like the rest of the code: check them before you change them.

- `OrderApi.checkout` (auth variant): catches every exception and returns 503 with null, bypassing `RestErrorHandler`.
- `OrderApi`: calls `CustomerService` and `ShoppingCartService` directly instead of going only through facades.
- `StoreContactRESTController` and `SystemRESTController`: old v0 style, `AjaxResponse` plus `response.sendError`; several methods do nothing.
- `ContentApi.addFolder`: mapped as DELETE `/content/folder`, returns 201, and has an empty body.
- `ShippingFacadeImpl.createPackage`: shipping packages live inside the shipping configuration JSON, not in their own table.
- `ReadableProductPopulator` and `ReadableProductMapper`: two copies of product-to-output conversion, v1 and v2, already drifting apart.
- `CategoryApi` checks admin groups in the controller; `ProductApi.create` and `CustomerApi.update` show no such check.
- GET `/api/v1/auth/cart/{code}/shipping` and GET cart endpoints write cart and quote tables, despite being reads.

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
- The explanations were written without reading all the code: 76 of the 312 longer methods behind the entry points that change data were read. The others are known by name, calls and tables only, so read the code itself for: `ProductRepositoryImpl.listByStore`, `UPSShippingQuote.getShippingQuotes`, `BeanStreamPayment.processTransaction`, `ReadableCustomerPopulator.populate`, `ReadableCustomerMapper.merge`, `DefaultPackagingImpl.getBoxPackagesDetails`, `OrderServiceImpl.caculateOrder`, `Stripe3Payment.buildException`, `StripePayment.buildException`, `IntegrationModulesLoader.loadModule`, `PayPalExpressCheckoutPayment.processTransaction`, `BeanStreamPayment.sendTransaction`, `DefaultEmailSenderImpl.send`, `ShippingDistancePreProcessorImpl.prePostProcessShippingQuotes`, `CustomShippingQuoteRules.getShippingQuotes` and 215 more.
- The analysis followed 99% of calls. It cannot see Spring wiring, reflection, AOP, XML config.
- Calls it could not follow, most common first: `i.getId` x9, `urn.ebay.apis.eBLBaseComponents.CurrencyCodeType.fromValue` x9, `i.getId().longValue` x8, `desc.getLanguage` x8, `desc.getLanguage().getCode` x8.
- No change hotspots: no commits in the last 12 months.
