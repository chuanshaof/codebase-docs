# Data model
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

92 entities, 82 with their own table. Fields, relations, enum values and repository queries per entity: [reference/data-model](reference/data-model.md).

## Core entities
The most connected entities and how they relate (one-to-many: `||--o{`).

Not drawn, because most entities point to them: `MerchantStore`.

```mermaid
erDiagram
  Country ||--o{ Zone : has
  Customer ||--o{ ProductReview : has
  Order ||--o{ OrderProduct : has
  Product ||--o{ ProductAvailability : has
  Product ||--o{ Category : has
  Product ||--o{ ProductVariant : has
  Product }o--|| Customer : has
  ProductAvailability }o--|| ProductVariant : has
  ProductReview }o--|| Product : has
  ShoppingCartItem }o--|| Product : has
  TaxRate }o--|| Country : has
  TaxRate }o--|| Zone : has
  ProductOption { string table "PRODUCT_OPTION" }
  ProductOptionValue { string table "PRODUCT_OPTION_VALUE" }
```

## All tables
By area, from the packages the entities sit in: [Catalog (30)](#catalog-30) · [Customer (11)](#customer-11) · [Order (11)](#order-11) · [Reference (8)](#reference-8) · [System (7)](#system-7) · [Shoppingcart (3)](#shoppingcart-3) · [Tax (3)](#tax-3) · [User (3)](#user-3) · [Content (2)](#content-2) · [Shipping (2)](#shipping-2) · [Merchant (1)](#merchant-1) · [Payments (1)](#payments-1)

### Catalog (30)
| table | entity | meaning |
|---|---|---|
| `CATALOG` | [Catalog](reference/data-model.md#catalog) | a named set of categories for a store. |
| `CATALOG_ENTRY` | [CatalogCategoryEntry](reference/data-model.md#catalogcategoryentry) | a category placed in a catalog. |
| `CATEGORY` | [Category](reference/data-model.md#category) | product category in a tree, with lineage and depth. |
| `CATEGORY_DESCRIPTION` | [CategoryDescription](reference/data-model.md#categorydescription) | category name and text per language. |
| `MANUFACTURER` | [Manufacturer](reference/data-model.md#manufacturer) | a product brand or maker. |
| `MANUFACTURER_DESCRIPTION` | [ManufacturerDescription](reference/data-model.md#manufacturerdescription) | manufacturer name per language. |
| `PRODUCT` | [Product](reference/data-model.md#product) | a catalog product with SKU, dimensions, type and tax class. |
| `PRODUCT_ATTRIBUTE` | [ProductAttribute](reference/data-model.md#productattribute) | an option value attached to a product, selectable or display-only. |
| `PRODUCT_AVAILABILITY` | [ProductAvailability](reference/data-model.md#productavailability) | stock quantity and order limits for a product or variant. |
| `PRODUCT_DESCRIPTION` | [ProductDescription](reference/data-model.md#productdescription) | product name and text per language. |
| `PRODUCT_DIGITAL` | [DigitalProduct](reference/data-model.md#digitalproduct) | a downloadable file attached to a product. |
| `PRODUCT_IMAGE` | [ProductImage](reference/data-model.md#productimage) | a product image or video link. |
| `PRODUCT_IMAGE_DESCRIPTION` | [ProductImageDescription](reference/data-model.md#productimagedescription) | image text per language. |
| `PRODUCT_OPTION` | [ProductOption](reference/data-model.md#productoption) | an option such as size or colour. |
| `PRODUCT_OPTION_DESC` | [ProductOptionDescription](reference/data-model.md#productoptiondescription) | option name per language. |
| `PRODUCT_OPTION_SET` | [ProductOptionSet](reference/data-model.md#productoptionset) | a set of options for a product type. |
| `PRODUCT_OPTION_VALUE` | [ProductOptionValue](reference/data-model.md#productoptionvalue) | a value of an option, such as red. |
| `PRODUCT_OPTION_VALUE_DESCRIPTION` | [ProductOptionValueDescription](reference/data-model.md#productoptionvaluedescription) | option value name per language. |
| `PRODUCT_PRICE` | [ProductPrice](reference/data-model.md#productprice) | a price on a stock record. |
| `PRODUCT_PRICE_DESCRIPTION` | [ProductPriceDescription](reference/data-model.md#productpricedescription) | price label per language. |
| `PRODUCT_RELATIONSHIP` | [ProductRelationship](reference/data-model.md#productrelationship) | links products to related products or groups. |
| `PRODUCT_REVIEW` | [ProductReview](reference/data-model.md#productreview) | a customer review of a product. |
| `PRODUCT_REVIEW_DESCRIPTION` | [ProductReviewDescription](reference/data-model.md#productreviewdescription) | product review text per language. |
| `PRODUCT_TYPE` | [ProductType](reference/data-model.md#producttype) | a product type definition. |
| `PRODUCT_TYPE_DESCRIPTION` | [ProductTypeDescription](reference/data-model.md#producttypedescription) | product type name per language. |
| `PRODUCT_VARIANT` | [ProductVariant](reference/data-model.md#productvariant) | a sellable SKU of a product. |
| `PRODUCT_VARIANT_GROUP` | [ProductVariantGroup](reference/data-model.md#productvariantgroup) | a group of variants sharing images. |
| `PRODUCT_VARIATION` | [ProductVariation](reference/data-model.md#productvariation) | an option and value combination that defines variants. |
| `PRODUCT_VAR_IMAGE` | [ProductVariantImage](reference/data-model.md#productvariantimage) | an image of a variant group. |
| `PRODUCT_VAR_IMAGE_DESCRIPTION` | [ProductVariantImageDescription](reference/data-model.md#productvariantimagedescription) | variant image text per language. |

### Customer (11)
| table | entity | meaning |
|---|---|---|
| `CUSTOMER` | [Customer](reference/data-model.md#customer) | a shopper account, belonging to one store. |
| `CUSTOMER_ATTRIBUTE` | [CustomerAttribute](reference/data-model.md#customerattribute) | a value a customer chose for a customer option. |
| `CUSTOMER_OPTION` | [CustomerOption](reference/data-model.md#customeroption) | a custom customer field definition. |
| `CUSTOMER_OPTION_DESC` | [CustomerOptionDescription](reference/data-model.md#customeroptiondescription) | customer option name per language. |
| `CUSTOMER_OPTION_SET` | [CustomerOptionSet](reference/data-model.md#customeroptionset) | links customer options to values. |
| `CUSTOMER_OPTION_VALUE` | [CustomerOptionValue](reference/data-model.md#customeroptionvalue) | an allowed value for a customer option. |
| `CUSTOMER_OPT_VAL_DESCRIPTION` | [CustomerOptionValueDescription](reference/data-model.md#customeroptionvaluedescription) | customer option value name per language. |
| `CUSTOMER_REVIEW` | [CustomerReview](reference/data-model.md#customerreview) | a review written about a customer. |
| `CUSTOMER_REVIEW_DESCRIPTION` | [CustomerReviewDescription](reference/data-model.md#customerreviewdescription) | customer review text per language. |
| `USERCONNECTION` | [AbstractUserConnectionWithCompositeKey](reference/data-model.md#abstractuserconnectionwithcompositekey) | social connection base mapped to `USERCONNECTION`. |
| `UserConnection` | [UserConnection](reference/data-model.md#userconnection) | a social login connection. |

### Order (11)
| table | entity | meaning |
|---|---|---|
| `FILE_HISTORY` | [FileHistory](reference/data-model.md#filehistory) | record of file downloads or changes (inferred from name). |
| `ORDERS` | [Order](reference/data-model.md#order) | a placed order with status, totals, addresses and payment type. |
| `ORDER_ACCOUNT` | [OrderAccount](reference/data-model.md#orderaccount) | a recurring or account order (inferred from name). |
| `ORDER_ACCOUNT_PRODUCT` | [OrderAccountProduct](reference/data-model.md#orderaccountproduct) | a product line on an order account (inferred). |
| `ORDER_ATTRIBUTE` | [OrderAttribute](reference/data-model.md#orderattribute) | extra key-value data on an order. |
| `ORDER_PRODUCT` | [OrderProduct](reference/data-model.md#orderproduct) | a product line on an order. |
| `ORDER_PRODUCT_ATTRIBUTE` | [OrderProductAttribute](reference/data-model.md#orderproductattribute) | chosen option on an order line. |
| `ORDER_PRODUCT_DOWNLOAD` | [OrderProductDownload](reference/data-model.md#orderproductdownload) | download right for a digital order line. |
| `ORDER_PRODUCT_PRICE` | [OrderProductPrice](reference/data-model.md#orderproductprice) | price on an order line. |
| `ORDER_STATUS_HISTORY` | [OrderStatusHistory](reference/data-model.md#orderstatushistory) | a status change on an order, with notification flag. |
| `ORDER_TOTAL` | [OrderTotal](reference/data-model.md#ordertotal) | a total line on an order, such as subtotal, tax or shipping. |

### Reference (8)
| table | entity | meaning |
|---|---|---|
| `COUNTRY` | [Country](reference/data-model.md#country) | a country with ISO code. |
| `COUNTRY_DESCRIPTION` | [CountryDescription](reference/data-model.md#countrydescription) | country name per language. |
| `CURRENCY` | [Currency](reference/data-model.md#currency) | a currency. |
| `GEOZONE` | [GeoZone](reference/data-model.md#geozone) | a group of zones, for tax or shipping (inferred). |
| `GEOZONE_DESCRIPTION` | [GeoZoneDescription](reference/data-model.md#geozonedescription) | geo zone name per language. |
| `LANGUAGE` | [Language](reference/data-model.md#language) | a supported language. |
| `ZONE` | [Zone](reference/data-model.md#zone) | a state or province. |
| `ZONE_DESCRIPTION` | [ZoneDescription](reference/data-model.md#zonedescription) | zone name per language. |

### System (7)
| table | entity | meaning |
|---|---|---|
| `CUSTOMER_OPTIN` | [CustomerOptin](reference/data-model.md#customeroptin) | a customer's consent to an opt-in. |
| `MERCHANT_CONFIGURATION` | [MerchantConfiguration](reference/data-model.md#merchantconfiguration) | per-store settings, including encrypted module configuration. |
| `MERCHANT_LOG` | [MerchantLog](reference/data-model.md#merchantlog) | per-store log entries, such as module errors (inferred). |
| `MODULE_CONFIGURATION` | [IntegrationModule](reference/data-model.md#integrationmodule) | an available payment or shipping module definition. |
| `OPTIN` | [Optin](reference/data-model.md#optin) | a consent type such as newsletter. |
| `SYSTEM_CONFIGURATION` | [SystemConfiguration](reference/data-model.md#systemconfiguration) | global system settings. |
| `SYSTEM_NOTIFICATION` | [SystemNotification](reference/data-model.md#systemnotification) | global system notices. |

### Shoppingcart (3)
| table | entity | meaning |
|---|---|---|
| `SHOPPING_CART` | [ShoppingCart](reference/data-model.md#shoppingcart) | a cart identified by a code. |
| `SHOPPING_CART_ATTR_ITEM` | [ShoppingCartAttributeItem](reference/data-model.md#shoppingcartattributeitem) | a chosen option on a cart item. |
| `SHOPPING_CART_ITEM` | [ShoppingCartItem](reference/data-model.md#shoppingcartitem) | a product line in a cart. |

### Tax (3)
| table | entity | meaning |
|---|---|---|
| `TAX_CLASS` | [TaxClass](reference/data-model.md#taxclass) | a tax category for products. |
| `TAX_RATE` | [TaxRate](reference/data-model.md#taxrate) | a tax rate per country or zone. |
| `TAX_RATE_DESCRIPTION` | [TaxRateDescription](reference/data-model.md#taxratedescription) | tax rate name per language. |

### User (3)
| table | entity | meaning |
|---|---|---|
| `PERMISSION` | [Permission](reference/data-model.md#permission) | a permission granted to groups. |
| `SM_GROUP` | [Group](reference/data-model.md#group) | a security group of users or customers. |
| `USERS` | [User](reference/data-model.md#user) | a staff user of the admin side. |

### Content (2)
| table | entity | meaning |
|---|---|---|
| `CONTENT` | [Content](reference/data-model.md#content) | a CMS page, box or file reference. |
| `CONTENT_DESCRIPTION` | [ContentDescription](reference/data-model.md#contentdescription) | content text per language. |

### Shipping (2)
| table | entity | meaning |
|---|---|---|
| `SHIPING_ORIGIN` | [ShippingOrigin](reference/data-model.md#shippingorigin) | the store's ship-from address. |
| `SHIPPING_QUOTE` | [Quote](reference/data-model.md#quote) | a stored shipping quote, mapped to `SHIPPING_QUOTE`. |

### Merchant (1)
| table | entity | meaning |
|---|---|---|
| `MERCHANT_STORE` | [MerchantStore](reference/data-model.md#merchantstore) | a store, possibly with a parent store. |

### Payments (1)
| table | entity | meaning |
|---|---|---|
| `SM_TRANSACTION` | [Transaction](reference/data-model.md#transaction) | a payment transaction on an order. |

