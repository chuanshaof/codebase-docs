# Architecture
Read in order: [0-overview](0-overview.md) > [1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md) · [6-integrations](6-integrations.md)

**On this page:**
1. [How a request moves through the code](#how-a-request-moves-through-the-code): the big picture of the layers a request passes through, and the modules they sit in
2. [Follow one request: Checkout of a cart](#follow-one-request-checkout-of-a-cart): one real request, class by class, down those layers
3. [Files to open first](#files-to-open-first): where to start reading the code

**Summary.** A request reaches a REST controller in `sm-shop`, which resolves the store and language, then calls a facade. The facade converts API objects with mappers or populators and calls core services in `sm-core`. Services use Spring Data repositories over the entities in `sm-core-model`. External systems sit behind module interfaces such as `PaymentModule`, `ShippingQuoteModule` and `FileGet`.

## How a request moves through the code
Each box is one kind of class (how many in brackets), grouped by build module; arrows are calls found in the code.

```mermaid
flowchart TD
  IN(["incoming requests"])
  subgraph mod_sm_core["sm-core"]
    sm_coreservices["services (60): business logic"]
    sm_corerepositories["repositories (81): read and write tables"]
  end
  subgraph mod_sm_shop["sm-shop"]
    sm_shopcontrollers["controllers (59): take requests"]
    sm_shopservices["services (40): business logic"]
  end
  IN --> sm_shopcontrollers
  sm_shopservices --> sm_coreservices
  sm_shopcontrollers --> sm_shopservices
  sm_coreservices --> sm_corerepositories
  sm_shopcontrollers --> sm_coreservices
  DB[("database: H2, MySQL")]
  sm_corerepositories --> DB
```

- **`sm-core`:** services, repositories, payment and shipping modules, file storage managers, email and search integration.
- **`sm-shop`:** the Spring Boot application, REST controllers, facades, mappers, populators and security.

## Follow one request: Checkout of a cart
`POST /api/v1/cart/{code}/checkout` as it moves down the boxes above, one class per box (traced from the code; the whole flow is in [flows](3-flows.md)).

1. **Take requests** (controller, sm-shop): `OrderApi`
2. **Business logic** (service, sm-shop): `facade.CustomerFacadeImpl`
3. **Business logic** (service, sm-core): `CustomerServiceImpl`
4. **Read and write tables** (repository, sm-core): `CustomerRepository`
5. **Database**: writes `CUSTOMER`, `CUSTOMER_ATTRIBUTE`, `ORDERS`, `ORDER_ATTRIBUTE`, `ORDER_PRODUCT`, `ORDER_PRODUCT_ATTRIBUTE` +8

## Files to open first
Open these to get your bearings before reading further:
1. **`ShopApplication.java`** (sm-shop): the entry point that starts Spring Boot.
2. **`OrderFacadeImpl.java`** (sm-shop): checkout, shipping quotes and order handling.
3. **`SalesManagerEntityServiceImpl.java`** (sm-core): base service every entity service extends.
4. **`RestErrorHandler.java`** (sm-shop): how exceptions become HTTP error responses.

**Look up while you work:** [reference/architecture](reference/architecture.md): each layer in detail, where each feature lives, and shared concerns (security, errors, caching...).
