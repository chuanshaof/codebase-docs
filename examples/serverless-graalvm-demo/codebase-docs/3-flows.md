# Key flows
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

Table and entity names are explained in [data-model](2-data-model.md).

## Create or replace a product (PUT /{id})

- Trigger: HTTP API `PUT /{id}` invokes `PutProductFunction`.

1. `ApiGatewayPutProductRequestHandler.handleRequest` logs the raw body and reads path parameter `id`.
2. Returns 400 if `id` is null, or if the body is null or empty.
3. `ObjectMapper.readValue(body, Product.class)` parses the body; an `IOException` gives 400.
4. Returns 400 if path `id` differs from `product.getId()`.
5. `DynamoDbProductStore.putProduct` builds the item with `ProductMapper.productToDynamoDb`.
6. `DynamoDbAsyncClient.putItem` writes to `${PRODUCT_TABLE_NAME}`; the store blocks on `.get()`.
7. Returns 201 `{"message": "Product created"}`.

- Data: writes one item (`PK`, name, price) to `${PRODUCT_TABLE_NAME}`; no reads.
- Outside calls: DynamoDB `PutItem` (not found in code).
- Failure: `InterruptedException`/`ExecutionException` from DynamoDB is logged in `putProduct` and swallowed. The caller still gets 201.
- Other exceptions (e.g. null price in `ProductMapper`, inferred) reach the handler's catch and return 500 with no body.
- An existing item with the same `PK` is overwritten (inferred: plain `PutItem` (not found in code), no condition shown).

## Delete a product (DELETE /{id})

- Trigger: HTTP API `DELETE /{id}` invokes `DeleteProductFunction`.

1. `ApiGatewayDeleteProductRequestHandler.handleRequest` reads `id`; null gives 400.
2. `DynamoDbProductStore.deleteProduct` calls `DynamoDbAsyncClient.deleteItem` with key `PK = id` and blocks on `.get()`.
3. Returns 200 `{"message": "Product deleted"}`.

- Data: writes (deletes) one item in `${PRODUCT_TABLE_NAME}`; no reads.
- Outside calls: DynamoDB `DeleteItem` (not found in code).
- Failure: SDK failures are logged and swallowed in `deleteProduct`, so the caller still gets 200.
- Only other runtime exceptions give 500 `{"message": "Failed to delete product"}`.
- Deleting a missing id also returns 200 (inferred: no existence check or condition shown).

## Get one product (GET /{id})

- Trigger: HTTP API `GET /{id}` invokes `GetProductFunction`.

1. `ApiGatewayGetProductRequestHandler.handleRequest` reads `id`; null gives 400.
2. `DynamoDbProductStore.getProduct` calls `DynamoDbAsyncClient.getItem` with key `PK` (body not excerpted).
3. `ProductMapper.productFromDynamoDB` builds a `Product` from `PK`, name and price.
4. Empty `Optional` gives 404 `{"message": "Product not found"}`.
5. `ObjectMapper.writeValueAsString` serialises the product; returns 200.

- Data: reads `${PRODUCT_TABLE_NAME}` only.
- Outside calls: DynamoDB `GetItem` (not found in code).
- Failure: `getProduct` is not wrapped in try/catch. Any exception it throws becomes a Lambda error (API Gateway 500, inferred).
- A JSON error gives 500 with no body.
- An item missing name or price would throw in `productFromDynamoDB` (inferred NPE).

## List all products (GET /)

- Trigger: HTTP API `GET /` invokes `GetAllProductFunction`.

1. `ApiGatewayGetAllProductRequestHandler.handleRequest` calls `DynamoDbProductStore.getAllProduct`.
2. The store calls `DynamoDbAsyncClient.scan` on `${PRODUCT_TABLE_NAME}` (from data section; method body not excerpted).
3. Items are mapped to `Product` (inferred via `ProductMapper.productFromDynamoDB`, which has two callers) and wrapped in `Products`.
4. `ObjectMapper.writeValueAsString(products)` builds the body; returns 200.

- Data: reads `${PRODUCT_TABLE_NAME}` only (full scan).
- Outside calls: DynamoDB `Scan` (not found in code).
- Failure: any store exception gives 500 `{"message": "Failed to get products"}`. A JSON error gives 500 with no body.
- Whether the scan follows pagination is unknown: `getAllProduct` is not excerpted.

## Deploy the application (CDK synth)

- Trigger: `InfrastructureApp.main`, run by the CDK CLI (inferred).

```mermaid
flowchart LR
  T(["main "])
  InfrastructureApp["InfrastructureApp"]
  T --> InfrastructureApp
```


1. `InfrastructureApp.main` creates `App` and reads `CDK_DEFAULT_ACCOUNT`/`CDK_DEFAULT_REGION`.
2. `InfrastructureStack` constructor creates table `Products` (partition key `PK`, string, pay-per-request).
3. It defines bundling: Docker image from the local Dockerfile, `mvn clean install -P native-image`, copy `function.zip`.
4. It creates four functions with handler class names, 256 MB, X-Ray, one-week logs, env `PRODUCT_TABLE_NAME`.
5. It grants read to the two GET functions and write to PUT/DELETE.
6. It creates `ProductsApi` with four routes, and output `ApiUrl` (export name `ApiUrl`).
7. `InfrastructureApp.main` passes `getFunctions()` to `DashboardStack`, then calls `app.synth()`.

- Data: none at runtime; creates the table.
- Outside calls: Docker build, Maven, AWS CloudFormation (inferred).
- Failure: a failed native build fails synth; nothing deploys (inferred).

## Build the performance dashboard

- Trigger: `DashboardStack` constructor, called from `InfrastructureApp.main`.

```mermaid
flowchart LR
  T(["main "])
  InfrastructureApp["InfrastructureApp"]
  T --> InfrastructureApp
```


1. For each function, `metricDuration` with statistic p50, then p90, period one minute.
2. For each function `i`, a `MathExpression` `(errors i / invocations i) * 100` labelled "<name> Error Rate".
3. For each function, metric `ConcurrentExecutions`, statistic Average, period one minute.
4. Four `GraphWidget`s (P90, P50, Error Rates, ConcurrentExecutions) in one row of dashboard `ProductsDashboard`.

- Data: none.
- Outside calls: CloudWatch (via CloudFormation, inferred).
- Failure: the error-rate expression has no guard for zero invocations (inferred: CloudWatch shows no value).
- The digest could not resolve calls on `f` here; this affects only the dashboard.

_Every entry point with the data and systems it reaches is listed in [api](5-api.md)._
