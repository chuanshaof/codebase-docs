# Risks, unused code, open questions
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

The worst risks are silent data loss: writes and deletes report success when DynamoDB failed.
Next come unguarded reads, an unpaginated scan and a public, unauthenticated API (inferred).

1. **Write failures reported as success.** `DynamoDbProductStore.putProduct` catches `InterruptedException | ExecutionException` and only logs. `ApiGatewayPutProductRequestHandler.handleRequest` then returns 201. Clients believe data was saved when it was not.
2. **Delete failures reported as success.** `DynamoDbProductStore.deleteProduct` swallows the same exceptions. `ApiGatewayDeleteProductRequestHandler.handleRequest` returns 200. Throttling or permission errors vanish into logs.
3. **No authentication on the API (inferred).** `InfrastructureStack` adds routes to `ProductsApi` without an authorizer. Anyone with `ApiUrl` can overwrite or delete products.
4. **Full-table scan on list.** `DynamoDbProductStore.getAllProduct` uses `scan`. Cost and latency grow with the table. Pagination handling is not visible; results may be truncated at 1 MB (inferred).
5. **Unhandled exceptions on get.** `ApiGatewayGetProductRequestHandler.handleRequest` does not catch errors from `productStore.getProduct`. A DynamoDB error or a malformed item crashes the invocation instead of returning a clean 500.
6. **Malformed items break reads.** `ProductMapper.productFromDynamoDB` calls `.s()` and `.n()` on attributes without null checks. One item missing name or price can fail get and, likely, list (inferred).
7. **No field validation on put.** `ApiGatewayPutProductRequestHandler.handleRequest` checks only id. A null price throws in `ProductMapper.productToDynamoDb` (500). A null name or negative price is stored unchecked (inferred).
8. **Silent overwrites.** `putProduct` uses `putItem` with no condition. PUT replaces an existing product but answers "Product created". Concurrent writers lose updates without notice (inferred).
9. **Request bodies in logs.** `ApiGatewayPutProductRequestHandler.handleRequest` logs the full body and the parsed product at INFO. Harmless for products, but a pattern to stop before real data arrives.
10. **Build runs as root with host Maven cache.** `InfrastructureStack` bundling uses `.user("root")` and mounts `~/.m2/`. A compromised dependency can write to the host cache. Builds also depend on local machine state.

Smaller notes: missing `Content-Type` on several error responses, and 500 responses without a body (`ApiGatewayGetProductRequestHandler`, `ApiGatewayGetAllProductRequestHandler`, `ApiGatewayPutProductRequestHandler`).

## Questions for the previous team

1. Was swallowing errors in `DynamoDbProductStore.putProduct` and `deleteProduct` deliberate, or a demo shortcut?
2. Is `ProductsApi` meant to be public? Is there an authorizer or WAF configured outside this code?
3. How large is the `Products` table expected to get, and does `getAllProduct` paginate the scan?
4. Is this a production service or a GraalVM performance benchmark? Which numbers from `ProductsDashboard` matter?
5. Should PUT distinguish create (201) from replace (200), or reject replacing an existing id?
6. Why is `Architecture.ARM_64` commented out in every function definition in `InfrastructureStack`?
7. Which tests call the handlers directly, and do any run against real DynamoDB?
8. Who owns the local Dockerfile used by `DockerImage.fromBuild(".")`, and which GraalVM version does it pin?

## Possibly unused code (0 types, 0 methods)
No static references found. Check deploy config, reflection and other functions before deleting.


## Change hotspots
Files changed most often recently. Many fix commits on one file usually mark fragile code.

_Not available: no commits in the period._

## Analysis gaps
- Call resolution 99%. Not visible: deploy-time wiring (event sources, IAM, environment values), reflection, other functions outside this repo.
- Most common unresolved calls: `f.getFunctionName` x3, `f.metricDuration` x2, `f.metric` x1
