# Risks, unused code, open questions
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

The biggest risks: an unauthenticated API that anyone can write to, and DynamoDB write failures reported as success.
Next come unguarded reads, unbounded scans, and missing validation.
Most impact is on data integrity and on trusting what the API returns.

1. **No authentication on the API.** `InfrastructureStack` constructor creates `ProductsApi` routes with no authorizer. Anyone with `ApiUrl` can create, overwrite and delete products (inferred from absence).
2. **Failed writes return success.** `DynamoDbProductStore.putProduct` and `deleteProduct` catch `InterruptedException | ExecutionException` and only log. `ApiGatewayPutProductRequestHandler.handleRequest` then returns 201, Delete returns 200. Clients and dashboards never see the failure.
3. **Error rate on the dashboard is understated.** Because of risk 2, swallowed DynamoDB errors are not Lambda errors. `DashboardStack` error-rate graphs miss them (inferred).
4. **Interrupt flag lost.** The same catches in `DynamoDbProductStore` swallow `InterruptedException` without restoring the interrupt status. Low impact in Lambda, but it hides shutdowns (inferred).
5. **Unguarded get-one.** `ApiGatewayGetProductRequestHandler.handleRequest` calls `productStore.getProduct` outside try/catch. A DynamoDB error becomes an unhandled Lambda error, not a clean 500 (inferred).
6. **Full-table scan on list.** `DynamoDbProductStore.getAllProduct` uses `scan`. Cost and latency grow with the table; pagination handling is unknown because the method is not excerpted.
7. **Silent overwrite and misleading status.** `ApiGatewayPutProductRequestHandler.handleRequest` uses plain `putItem` and always says "Product created" (201). Concurrent writers overwrite each other; no optimistic locking.
8. **No field validation.** PUT checks only id and body presence. A null price fails in `ProductMapper.productToDynamoDb` (500, inferred). A null name may store a null attribute (inferred).
9. **Fragile read mapping.** `ProductMapper.productFromDynamoDB` assumes `name` and `price` exist. Any item written outside this code without them breaks get and list (inferred NPE).
10. **Logs carry full request bodies.** `ApiGatewayPutProductRequestHandler.handleRequest` logs `event.getBody()` and the parsed product at info. Fine for demo data; a problem if products ever hold sensitive fields.

Also worth knowing:

- Table name is fixed to `Products` in `InfrastructureStack`. Two deployments in one account and region will collide (inferred).
- Builds need local Docker and mount `~/.m2/`, running as `root` (`InfrastructureStack` bundling options).
- Several error responses lack `Content-Type` or a body, so clients must handle empty 500s.

## Questions for the previous team

1. Is this a performance demo only, or is something real calling `ProductsApi`?
2. Was the API left without auth on purpose? Is there an authorizer or WAF outside this code?
3. Why do `putProduct` and `deleteProduct` swallow DynamoDB errors? Is that intended for the benchmark?
4. Does `getAllProduct` follow scan pagination, and how large is the table expected to grow?
5. Should PUT distinguish create (201) from update (200), or reject overwrites?
6. Is ARM64 commented out because of a native-image build issue, or by choice?
7. Where is the Dockerfile for the GraalVM build, and which GraalVM version does it pin?
8. Are there native-image reflection configs for Jackson and the AWS SDK, and how are they kept in sync?

## Possibly unused code (0 types, 0 methods)
No static references found. Check deploy config, reflection and other functions before deleting.


## Change hotspots
Files changed most often recently. Many fix commits on one file usually mark fragile code.

_Not available: no commits in the period._

## Analysis gaps
- Call resolution 99%. Not visible: deploy-time wiring (event sources, IAM, environment values), reflection, other functions outside this repo.
- Most common unresolved calls: `f.getFunctionName` x3, `f.metricDuration` x2, `f.metric` x1
