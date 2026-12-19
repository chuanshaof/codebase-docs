# Integrations and configuration
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Outside systems the code calls, found from library calls on fields. Config values are never read, only key names.

## Outside calls
| library class | methods | called from |
|---|---|---|
| `com.fasterxml.jackson.databind.ObjectMapper` | readValue, writeValueAsString | ApiGatewayGetAllProductRequestHandler, ApiGatewayGetProductRequestHandler, ApiGatewayPutProductRequestHandler |
| `software.amazon.awssdk.services.dynamodb.DynamoDbAsyncClient` | deleteItem, getItem, putItem, scan | DynamoDbProductStore |

## Messaging, schedules, startup
| kind | detail | handler |
|---|---|---|
| main |  | `InfrastructureApp.main` |
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayDeleteProductRequestHandler.handleRequest` |
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayGetAllProductRequestHandler.handleRequest` |
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayGetProductRequestHandler.handleRequest` |
| lambda | APIGatewayV2HTTPEvent | `ApiGatewayPutProductRequestHandler.handleRequest` |

## Configuration keys by file
