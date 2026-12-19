# Code digest: serverless-graalvm-demo
17 source files (Java and Kotlin), 1120 lines, 12 types. Call resolution 99% (static analysis; reflection/DI wiring not visible).
Modules: infrastructure 0.1 (parent -); serverless-graalvm-demo 1.0 (parent -); products 1.0 (parent -)
Dependencies: aws-lambda-java-core, aws-lambda-java-events, aws-lambda-java-runtime-interface-client, aws-xray-recorder-sdk-apache-http, aws-xray-recorder-sdk-aws-sdk, aws-xray-recorder-sdk-aws-sdk-instrumentor, aws-xray-recorder-sdk-aws-sdk-v2, aws-xray-recorder-sdk-core, assertj-core, nativeimage, junit-jupiter, mockito-core, jsonassert, slf4j-simple, aws-cdk-lib, aws-crt-client, dynamodb, constructs
Analysed: commit 8146742a52f9 on HEAD (2024-09-27). Versions: Java 17.
Config keys (values omitted): 

## Entry points
| trigger | handler |
|---|---|
| main | InfrastructureApp.main |
| lambda APIGatewayV2HTTPEvent | ApiGatewayDeleteProductRequestHandler.handleRequest |
| lambda APIGatewayV2HTTPEvent | ApiGatewayGetAllProductRequestHandler.handleRequest |
| lambda APIGatewayV2HTTPEvent | ApiGatewayGetProductRequestHandler.handleRequest |
| lambda APIGatewayV2HTTPEvent | ApiGatewayPutProductRequestHandler.handleRequest |

## Flows (call trees from each entry point; getters and copy-setters hidden; each subtree shown once; EXT = external system, DB = repository)
### main -> InfrastructureApp.main
- (no project calls)
### lambda APIGatewayV2HTTPEvent -> ApiGatewayDeleteProductRequestHandler.handleRequest
- DynamoDbProductStore.deleteProduct  [SQL DYNAMODB WRITE ${PRODUCT_TABLE_NAME}]  (via ProductStore)
  - EXT DynamoDbAsyncClient.deleteItem(DeleteItemRequest.builder() .tableName(PRODUCT_TABLE_NAME) .key(Map.of)
### lambda APIGatewayV2HTTPEvent -> ApiGatewayGetAllProductRequestHandler.handleRequest
- EXT ObjectMapper.writeValueAsString(products)
### lambda APIGatewayV2HTTPEvent -> ApiGatewayGetProductRequestHandler.handleRequest
- DynamoDbProductStore.getProduct  [SQL DYNAMODB READ ${PRODUCT_TABLE_NAME}]  (via ProductStore)
  - EXT DynamoDbAsyncClient.getItem(GetItemRequest.builder() .key(Map.of("PK", AttributeValue.builder().s()
  - ProductMapper.productFromDynamoDB
- EXT ObjectMapper.writeValueAsString(product.get())
### lambda APIGatewayV2HTTPEvent -> ApiGatewayPutProductRequestHandler.handleRequest
- EXT ObjectMapper.readValue(event.getBody(), Product.class)
- DynamoDbProductStore.putProduct  [SQL DYNAMODB WRITE ${PRODUCT_TABLE_NAME}]  (via ProductStore)
  - EXT DynamoDbAsyncClient.putItem(PutItemRequest.builder() .tableName(PRODUCT_TABLE_NAME) .item(ProductM)
  - ProductMapper.productToDynamoDb

## Data and integrations
- DynamoDB table `${PRODUCT_TABLE_NAME}`: DYNAMODB READ by DynamoDbProductStore.getAllProduct; DYNAMODB READ by DynamoDbProductStore.getProduct; DYNAMODB WRITE by DynamoDbProductStore.deleteProduct; DYNAMODB WRITE by DynamoDbProductStore.putProduct
- table `${PRODUCT_TABLE_NAME}` items (inferred from writes): key PK; PK string, name string, price number
- uses com.fasterxml.jackson.databind.ObjectMapper: writeValueAsString from ApiGatewayGetAllProductRequestHandler, ApiGatewayGetProductRequestHandler; readValue from ApiGatewayPutProductRequestHandler
- uses software.amazon.awssdk.services.dynamodb.DynamoDbAsyncClient: getItem from DynamoDbProductStore "PK"; putItem from DynamoDbProductStore; deleteItem from DynamoDbProductStore "PK"; scan from DynamoDbProductStore

## Type catalog (signatures only)
- **DashboardStack** (other class, infrastructure/src/main/java/software/amazonaws/example/infrastructure/DashboardStack.java) : Stack
- **InfrastructureApp** (other class, infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureApp.java)
  methods: main(String[])
- **InfrastructureStack** (other class, infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureStack.java) : Stack
  methods: getFunctions(): List<Function>
- **ApiGatewayDeleteProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayDeleteProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **ApiGatewayGetAllProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetAllProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **ApiGatewayGetProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **ApiGatewayPutProductRequestHandler** (other class, software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java) : RequestHandler<APIGatewayV2HTTPEvent, APIGatewayV2HTTPResponse>
  methods: handleRequest(APIGatewayV2HTTPEvent, Context): APIGatewayV2HTTPResponse
- **Product** (other class, software/products/src/main/java/software/amazonaws/example/product/model/Product.java)
  methods: getId(): String; setId(String); getName(): String; setName(String); getPrice(): BigDecimal; setPrice(BigDecimal); toString(): String
- **Products** (other class, software/products/src/main/java/software/amazonaws/example/product/model/Products.java)
  methods: getProducts(): List<Product>; setProducts(List<Product>)
- **ProductStore** (other interface, software/products/src/main/java/software/amazonaws/example/product/store/ProductStore.java)
  methods: getProduct(String): Optional<Product>; putProduct(Product); deleteProduct(String); getAllProduct(): Products
- **DynamoDbProductStore** (other class, software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/DynamoDbProductStore.java) : ProductStore
  methods: getProduct(String): Optional<Product>; putProduct(Product); deleteProduct(String); getAllProduct(): Products
- **ProductMapper** (other class, software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/ProductMapper.java)
  methods: productFromDynamoDB(Map<String, AttributeValue>): Product; productToDynamoDb(Product): Map<String, AttributeValue>

## Possibly unused (no static references; check reflection, DI, config before deleting)
## Most-called methods
- ApiGatewayPutProductRequestHandler.handleRequest: 3 callers
- ProductStore.getProduct: 3 callers
- ApiGatewayGetProductRequestHandler.handleRequest: 2 callers
- Product.setPrice: 2 callers
- ProductMapper.productFromDynamoDB: 2 callers
## Analysis gaps
- unresolved call receivers (top): f.getFunctionName x3, f.metricDuration x2, f.metric x1
