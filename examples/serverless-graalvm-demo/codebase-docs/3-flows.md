# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

## Create or replace a product (PUT /{id})

Trigger: API Gateway `PUT /{id}` to the `PutProductFunction` Lambda, handler `ApiGatewayPutProductRequestHandler.handleRequest`.

```mermaid
flowchart LR
  T(["lambda APIGatewayV2HTTPEvent"])
  ApiGatewayPutProductRequestHandler["ApiGatewayPutProductRequestHandler"]
  DynamoDbProductStore["DynamoDbProductStore"]
  ProductMapper["ProductMapper"]
  T --> ApiGatewayPutProductRequestHandler
  ApiGatewayPutProductRequestHandler --> DynamoDbProductStore
  DynamoDbProductStore --> ProductMapper
  W[("flow writes: ${PRODUCT_TABLE_NAME}")]
  ApiGatewayPutProductRequestHandler -.-> W
  X{{"flow calls outside: DynamoDbAsyncClient, ObjectMapper"}}
  ApiGatewayPutProductRequestHandler -.-> X
```


1. `ApiGatewayPutProductRequestHandler.handleRequest` logs the raw body, then reads `id` from path parameters.
2. Rejects missing `id` (400) and empty body (400).
3. `ObjectMapper.readValue(event.getBody(), Product.class)` parses the body; parse failure returns 400.
4. Rejects a path `id` that differs from `product.getId()` (400).
5. `DynamoDbProductStore.putProduct` calls `ProductMapper.productToDynamoDb`, then `DynamoDbAsyncClient.putItem(...).get()`.
6. Returns 201 `"Product created"`.

Data: writes one item to `${PRODUCT_TABLE_NAME}` (`Products`) with `PK`, name, price. Reads nothing.

Outside calls: DynamoDB `putItem`.

On failure:
- DynamoDB errors surface as `ExecutionException`, caught in `putProduct` and only logged. The client still gets 201.
- A null price throws `NullPointerException` in `productToDynamoDb` (inferred). The handler's `catch (Exception)` turns it into 500 with no body.
- An existing item is silently overwritten (inferred from `putItem` semantics).

## Delete a product (DELETE /{id})

Trigger: API Gateway `DELETE /{id}`, handler `ApiGatewayDeleteProductRequestHandler.handleRequest`.

```mermaid
flowchart LR
  T(["lambda APIGatewayV2HTTPEvent"])
  ApiGatewayDeleteProductRequestHandler["ApiGatewayDeleteProductRequestHandler"]
  DynamoDbProductStore["DynamoDbProductStore"]
  T --> ApiGatewayDeleteProductRequestHandler
  ApiGatewayDeleteProductRequestHandler --> DynamoDbProductStore
  W[("flow writes: ${PRODUCT_TABLE_NAME}")]
  ApiGatewayDeleteProductRequestHandler -.-> W
  X{{"flow calls outside: DynamoDbAsyncClient"}}
  ApiGatewayDeleteProductRequestHandler -.-> X
```


1. `ApiGatewayDeleteProductRequestHandler.handleRequest` reads `id` from path parameters; missing returns 400.
2. `DynamoDbProductStore.deleteProduct` calls `DynamoDbAsyncClient.deleteItem` with key `PK = id`, blocking on `.get()`.
3. Returns 200 `"Product deleted"`.

Data: writes (deletes) one item in `${PRODUCT_TABLE_NAME}`. Reads nothing.

Outside calls: DynamoDB `deleteItem`.

On failure:
- `deleteProduct` catches `InterruptedException | ExecutionException` and logs. The handler still returns 200.
- The handler's own `catch (Exception)` returning 500 only fires for exceptions outside those two types.
- Deleting an id that does not exist also returns 200 (inferred: no condition expression and no existence check).

## Get one product (GET /{id})

Trigger: API Gateway `GET /{id}`, handler `ApiGatewayGetProductRequestHandler.handleRequest`.

```mermaid
flowchart LR
  T(["lambda APIGatewayV2HTTPEvent"])
  ApiGatewayGetProductRequestHandler["ApiGatewayGetProductRequestHandler"]
  DynamoDbProductStore["DynamoDbProductStore"]
  ProductMapper["ProductMapper"]
  T --> ApiGatewayGetProductRequestHandler
  ApiGatewayGetProductRequestHandler --> DynamoDbProductStore
  DynamoDbProductStore --> ProductMapper
  X{{"flow calls outside: DynamoDbAsyncClient, ObjectMapper"}}
  ApiGatewayGetProductRequestHandler -.-> X
```


1. Reads `id` from path parameters; missing returns 400.
2. `DynamoDbProductStore.getProduct` calls `DynamoDbAsyncClient.getItem` with key `PK`.
3. `ProductMapper.productFromDynamoDB` builds a `Product` from `PK`, name and price.
4. Empty `Optional` returns 404 `"Product not found"`.
5. `ObjectMapper.writeValueAsString(product.get())` returns 200 with the product JSON.

Data: reads one item from `${PRODUCT_TABLE_NAME}`. Writes nothing.

Outside calls: DynamoDB `getItem`.

On failure:
- `productStore.getProduct` is not wrapped in a try/catch. Any exception it throws escapes to the Lambda runtime (inferred: API Gateway then returns a generic error).
- An item missing name or price makes `productFromDynamoDB` throw `NullPointerException` (inferred), with the same result.
- Serialisation failure returns 500 with no body.
- How `getProduct` handles `ExecutionException` is not visible in the excerpts.

## List all products (GET /)

Trigger: API Gateway `GET /`, handler `ApiGatewayGetAllProductRequestHandler.handleRequest`.

```mermaid
flowchart LR
  T(["lambda APIGatewayV2HTTPEvent"])
  ApiGatewayGetAllProductRequestHandler["ApiGatewayGetAllProductRequestHandler"]
  ProductMapper["ProductMapper"]
  T --> ApiGatewayGetAllProductRequestHandler
  X{{"flow calls outside: DynamoDbAsyncClient, ObjectMapper"}}
  ApiGatewayGetAllProductRequestHandler -.-> X
```


1. `ApiGatewayGetAllProductRequestHandler.handleRequest` calls `productStore.getAllProduct()`.
2. `DynamoDbProductStore.getAllProduct` runs a DynamoDB `scan` (digest integration list) and returns `Products`.
3. `ObjectMapper.writeValueAsString(products)` returns 200 with `{ "products": [...] }` (inferred from `Products.getProducts`).

Data: reads the whole `${PRODUCT_TABLE_NAME}` table. Writes nothing.

Outside calls: DynamoDB `scan`.

On failure:
- Any exception from the store returns 500 `"Failed to get products"`; the error is logged with stack trace.
- Serialisation failure returns 500 with no body.
- Whether the scan follows pagination (`LastEvaluatedKey` (not found in code)) is not visible; the method body is not in the excerpts.

## Deploy the stack (CDK synth)

Trigger: `InfrastructureApp.main`, run by the CDK CLI (inferred).

```mermaid
flowchart LR
  T(["main "])
  InfrastructureApp["InfrastructureApp"]
  T --> InfrastructureApp
```


1. `InfrastructureApp.main` creates `InfrastructureStack` (`GraalVMPerfTestStack`) with account and region from `CDK_DEFAULT_ACCOUNT` / `CDK_DEFAULT_REGION`.
2. `InfrastructureStack` constructor creates the `Products` table, partition key `PK`, pay-per-request.
3. It bundles the function code in Docker with `mvn clean install -P native-image`.
4. It creates four `PROVIDED_AL2023` functions, 256 MB, X-Ray active, env `PRODUCT_TABLE_NAME`.
5. It grants read or write on the table per function and adds four HTTP routes on `ProductsApi`.
6. It exports the API endpoint as `ApiUrl`.
7. `DashboardStack` (`GraalVMDashboard`) builds the `ProductsDashboard` from `InfrastructureStack.getFunctions`.
8. `app.synth()` writes the CloudFormation templates.

Data: creates the DynamoDB table; no item reads or writes.

On failure: a bundling failure (Docker, Maven, GraalVM) stops synth. The exported name `ApiUrl` must be unique per account and region (inferred from CloudFormation rules).

## Monitoring dashboard

Trigger: built during `InfrastructureApp.main` by the `DashboardStack` constructor.

```mermaid
flowchart LR
  T(["main "])
  InfrastructureApp["InfrastructureApp"]
  T --> InfrastructureApp
```


1. For each function, `f.metricDuration` with statistic `p50`, 1-minute period: "P50 Duration" graph.
2. Same with `p90`: "P90 Duration" graph.
3. Per function, a `MathExpression` `(errors / invocations) * 100`: "Error Rates" graph.
4. `f.metric("ConcurrentExecutions")` average: "ConcurrentExecutions" graph.
5. Creates `ProductsDashboard` with the four widgets in one row.

Data: none. Outside calls: CloudWatch, at deploy time only.

On failure: the calls on `f` are unresolved in the digest's analysis gaps. This does not affect runtime behaviour.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
