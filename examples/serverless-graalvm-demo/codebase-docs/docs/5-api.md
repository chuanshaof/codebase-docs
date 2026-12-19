# API
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

No HTTP endpoints declared in the code. Every detail per entry point (tables read, outside systems, classes it goes through): [reference/api](reference/api.md). Routes set outside the code, such as in deploy config, are not read: a function behind an HTTP route shows as its trigger here.

## Other entry points
| trigger | handler | changes |
|---|---|---|
| lambda APIGatewayV2HTTPEvent | `ApiGatewayDeleteProductRequestHandler.handleRequest` | ${PRODUCT_TABLE_NAME} |
| lambda APIGatewayV2HTTPEvent | `ApiGatewayGetAllProductRequestHandler.handleRequest` | - |
| lambda APIGatewayV2HTTPEvent | `ApiGatewayGetProductRequestHandler.handleRequest` | - |
| lambda APIGatewayV2HTTPEvent | `ApiGatewayPutProductRequestHandler.handleRequest` | ${PRODUCT_TABLE_NAME} |
| main  | `InfrastructureApp.main` | - |
