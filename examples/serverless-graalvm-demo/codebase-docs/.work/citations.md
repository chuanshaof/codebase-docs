# Citation check

127 names cited by the model were checked against the code graph: 122 found, 5 not found. Not-found names are marked "(not found in code)" in the docs; check each one by hand. Library classes and prose are not checked.

| part | name | kind | found |
|---|---|---|---|
| README.md | `InfrastructureStack` | class | yes |
| README.md | `GraalVMPerfTestStack` | mention | yes |
| README.md | `InfrastructureApp.main` | member | yes |
| README.md | `DashboardStack` | class | yes |
| README.md | `ProductsApi` | mention | yes |
| README.md | `PUT /{id}` | path | yes |
| README.md | `ApiGatewayPutProductRequestHandler` | class | yes |
| README.md | `GET /{id}` | path | yes |
| README.md | `ApiGatewayGetProductRequestHandler` | class | yes |
| README.md | `GET /` | path | yes |
| README.md | `ApiGatewayGetAllProductRequestHandler` | class | yes |
| README.md | `DELETE /{id}` | path | yes |
| README.md | `ApiGatewayDeleteProductRequestHandler` | class | yes |
| README.md | `PROVIDED_AL2023` | mention | yes |
| README.md | `infrastructure` | package | yes |
| README.md | `target/function.zip` | file | **NO** |
| README.md | `PRODUCT_TABLE_NAME` | mention | yes |
| README.md | `CDK_DEFAULT_ACCOUNT` | mention | yes |
| README.md | `CDK_DEFAULT_REGION` | mention | yes |
| README.md | `infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureStack.java` | file | yes |
| README.md | `software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java` | file | yes |
| README.md | `software/products/src/main/java/software/amazonaws/example/product/store/ProductStore.java` | file | yes |
| README.md | `software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/DynamoDbProductStore.java` | file | yes |
| README.md | `software/products/src/main/java/software/amazonaws/example/product/store/dynamodb/ProductMapper.java` | file | yes |
| README.md | `software/products/src/main/java/software/amazonaws/example/product/model/Product.java` | file | yes |
| README.md | `infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureApp.java` | file | yes |
| README.md | `DashboardStack.java` | file | yes |
| architecture.md | `ProductStore` | class | yes |
| architecture.md | `software.amazonaws.example.infrastructure` | package | yes |
| architecture.md | `InfrastructureApp.main` | member | yes |
| architecture.md | `InfrastructureStack` | class | yes |
| architecture.md | `DashboardStack` | class | yes |
| architecture.md | `Products` | mention | yes |
| architecture.md | `ProductsApi` | mention | yes |
| architecture.md | `ApiUrl` | mention | yes |
| architecture.md | `ProductsDashboard` | mention | yes |
| architecture.md | `software.amazonaws.example.product` | package | yes |
| architecture.md | `entrypoints` | package | yes |
| architecture.md | `model` | package | yes |
| architecture.md | `Product` | class | yes |
| architecture.md | `store` | package | yes |
| architecture.md | `getProduct` | method | yes |
| architecture.md | `putProduct` | method | yes |
| architecture.md | `deleteProduct` | method | yes |
| architecture.md | `getAllProduct` | method | yes |
| architecture.md | `store.dynamodb` | package | yes |
| architecture.md | `DynamoDbProductStore` | class | yes |
| architecture.md | `ProductMapper` | class | yes |
| architecture.md | `../software/` | file | yes |
| architecture.md | `PROVIDED_AL2023` | mention | yes |
| architecture.md | `Tracing.ACTIVE` | mention | yes |
| architecture.md | `PRODUCT_TABLE_NAME` | mention | yes |
| architecture.md | `ApiGatewayGetProductRequestHandler()` | class | yes |
| architecture.md | `handleRequest` | method | yes |
| architecture.md | `id` | mention | yes |
| architecture.md | `PK` | mention | yes |
| architecture.md | `DynamoDbProductStore.putProduct` | member | yes |
| architecture.md | `ProductMapper.productToDynamoDb` | member | yes |
| architecture.md | `ApiGatewayGetProductRequestHandler.handleRequest` | member | yes |
| architecture.md | `productStore.getAllProduct()` | call | yes |
| architecture.md | `f.getFunctionName` | call | yes |
| flows.md | `PUT /{id}` | path | yes |
| flows.md | `PutProductFunction` | mention | yes |
| flows.md | `ApiGatewayPutProductRequestHandler.handleRequest` | member | yes |
| flows.md | `id` | mention | yes |
| flows.md | `product.getId()` | call | yes |
| flows.md | `DynamoDbProductStore.putProduct` | member | yes |
| flows.md | `ProductMapper.productToDynamoDb` | member | yes |
| flows.md | `${PRODUCT_TABLE_NAME}` | table | yes |
| flows.md | `PK` | mention | yes |
| flows.md | `PutItem` | class | **NO** |
| flows.md | `putProduct` | method | yes |
| flows.md | `ProductMapper` | class | yes |
| flows.md | `DELETE /{id}` | path | yes |
| flows.md | `DeleteProductFunction` | mention | yes |
| flows.md | `ApiGatewayDeleteProductRequestHandler.handleRequest` | member | yes |
| flows.md | `DynamoDbProductStore.deleteProduct` | member | yes |
| flows.md | `DeleteItem` | class | **NO** |
| flows.md | `deleteProduct` | method | yes |
| flows.md | `GET /{id}` | path | yes |
| flows.md | `GetProductFunction` | mention | yes |
| flows.md | `ApiGatewayGetProductRequestHandler.handleRequest` | member | yes |
| flows.md | `DynamoDbProductStore.getProduct` | member | yes |
| flows.md | `ProductMapper.productFromDynamoDB` | member | yes |
| flows.md | `Product` | class | yes |
| flows.md | `GetItem` | class | **NO** |
| flows.md | `getProduct` | method | yes |
| flows.md | `productFromDynamoDB` | method | yes |
| flows.md | `GET /` | path | yes |
| flows.md | `GetAllProductFunction` | mention | yes |
| flows.md | `ApiGatewayGetAllProductRequestHandler.handleRequest` | member | yes |
| flows.md | `DynamoDbProductStore.getAllProduct` | member | yes |
| flows.md | `Products` | mention | yes |
| flows.md | `Scan` | class | **NO** |
| flows.md | `getAllProduct` | method | yes |
| flows.md | `InfrastructureApp.main` | member | yes |
| flows.md | `CDK_DEFAULT_ACCOUNT` | mention | yes |
| flows.md | `CDK_DEFAULT_REGION` | mention | yes |
| flows.md | `InfrastructureStack` | class | yes |
| flows.md | `PRODUCT_TABLE_NAME` | mention | yes |
| flows.md | `ProductsApi` | mention | yes |
| flows.md | `ApiUrl` | mention | yes |
| flows.md | `getFunctions()` | method | yes |
| flows.md | `DashboardStack` | class | yes |
| flows.md | `ConcurrentExecutions` | mention | yes |
| flows.md | `ProductsDashboard` | mention | yes |
| risks.md | `InfrastructureStack` | class | yes |
| risks.md | `ProductsApi` | mention | yes |
| risks.md | `ApiUrl` | mention | yes |
| risks.md | `DynamoDbProductStore.putProduct` | member | yes |
| risks.md | `deleteProduct` | method | yes |
| risks.md | `ApiGatewayPutProductRequestHandler.handleRequest` | member | yes |
| risks.md | `DashboardStack` | class | yes |
| risks.md | `DynamoDbProductStore` | class | yes |
| risks.md | `ApiGatewayGetProductRequestHandler.handleRequest` | member | yes |
| risks.md | `productStore.getProduct` | call | yes |
| risks.md | `DynamoDbProductStore.getAllProduct` | member | yes |
| risks.md | `scan` | method | yes |
| risks.md | `putItem` | method | yes |
| risks.md | `ProductMapper.productToDynamoDb` | member | yes |
| risks.md | `ProductMapper.productFromDynamoDB` | member | yes |
| risks.md | `name` | mention | yes |
| risks.md | `price` | mention | yes |
| risks.md | `Products` | mention | yes |
| risks.md | `root` | mention | yes |
| risks.md | `putProduct` | method | yes |
| risks.md | `getAllProduct` | method | yes |
