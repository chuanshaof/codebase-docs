# Data model reference (every detail)
Read in order: [0-overview](../0-overview.md) > [1-architecture](../1-architecture.md) > [2-data-model](../2-data-model.md) > [3-flows](../3-flows.md) > [4-risks](../4-risks.md) | Look up: [5-api](../5-api.md) · [6-integrations](../6-integrations.md) | Readable summary of this page: one folder up.

0 entities (JPA and DynamoDB). Relations are fields whose type names another entity.

| entity | table | repository | meaning |
|---|---|---|---|

## Tables used from SQL, JPQL and DynamoDB calls
| table | used by |
|---|---|
| `${PRODUCT_TABLE_NAME}` | DYNAMODB READ in `DynamoDbProductStore.getAllProduct`; DYNAMODB READ in `DynamoDbProductStore.getProduct`; DYNAMODB WRITE in `DynamoDbProductStore.deleteProduct`; DYNAMODB WRITE in `DynamoDbProductStore.putProduct` |

## Items written by this code (tables with no entity class)
Inferred from the calls that write them. Other code writing the same table may add attributes.

| table | key | attributes |
|---|---|---|
| `${PRODUCT_TABLE_NAME}` | `PK` | `PK` string, `name` string, `price` number |
