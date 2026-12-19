# Data model
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

0 entities, 0 with their own table. Fields, relations, enum values and repository queries per entity: [reference/data-model](reference/data-model.md).

## All tables
| table | entity | meaning |
|---|---|---|
| `${PRODUCT_TABLE_NAME}` | - | key `PK`; attributes this code writes: `PK` string, `name` string, `price` number |
