# API reference (every detail)
Read in order: [0-overview](../0-overview.md) > [1-architecture](../1-architecture.md) > [2-data-model](../2-data-model.md) > [3-flows](../3-flows.md) > [4-risks](../4-risks.md) | Look up: [5-api](../5-api.md) · [6-integrations](../6-integrations.md) | Readable summary of this page: one folder up.

0 HTTP endpoints in 0 controllers. "Reaches" = tables and external systems found by following calls up to 6 levels from the handler (static analysis: interface calls may miss some).

## Other entry points (messages, schedules, startup)
| kind | detail | handler | writes | only reads | reaches external | goes through (nearest first) |
|---|---|---|---|---|---|---|
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayDeleteProductRequestHandler.handleRequest` (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayDeleteProductRequestHandler.java) | ${PRODUCT_TABLE_NAME} |  | DynamoDbAsyncClient | ProductStore, DynamoDbProductStore |
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayGetAllProductRequestHandler.handleRequest` (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetAllProductRequestHandler.java) |  | ${PRODUCT_TABLE_NAME} | DynamoDbAsyncClient, ObjectMapper | ProductStore, ProductMapper |
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayGetProductRequestHandler.handleRequest` (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayGetProductRequestHandler.java) |  | ${PRODUCT_TABLE_NAME} | DynamoDbAsyncClient, ObjectMapper | ProductStore, DynamoDbProductStore, ProductMapper |
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayPutProductRequestHandler.handleRequest` (software/products/src/main/java/software/amazonaws/example/product/entrypoints/ApiGatewayPutProductRequestHandler.java) | ${PRODUCT_TABLE_NAME} |  | DynamoDbAsyncClient, ObjectMapper | ProductStore, DynamoDbProductStore, ProductMapper |
| main |  | `InfrastructureApp.main` (infrastructure/src/main/java/software/amazonaws/example/infrastructure/InfrastructureApp.java) |  |  |  |  |
