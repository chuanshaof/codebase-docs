# codebase-docs

Onboarding docs for a codebase you have inherited, made by a Claude Code plugin. Point it at a Spring or Java/Kotlin
AWS Lambda repo; it writes a folder of linked pages: overview, architecture, data model, key flows, risks, API and
integrations, with diagrams. It needs no README, no build and no running app: it reads the source.

## Install

In Claude Code:

```
/plugin marketplace add chuanshaof/codebase-docs
/plugin install codebase-docs@codebase-docs
```

Later, `/plugin marketplace update codebase-docs` gets a new version. To try it for one session without installing,
download `codebase-docs-<version>.zip` from [Releases](https://github.com/chuanshaof/codebase-docs/releases) and run
`claude --plugin-dir path/to/codebase-docs-<version>.zip`.

**Needs:** Python 3.9+ on PATH, and PyPI reachable on the first run: the skill installs its own packages
(tree-sitter, about 20 MB) into a private virtualenv. On Windows, Git for Windows, whose `sh` the skill runs.
Optional: git, for the analysed commit and change hotspots. When Python or PyPI is missing, the skill stops at its
first step with an `ERROR:` line that names the cause.

## Use

In Claude Code, run the skill for your stack on the repo:

```
/codebase-docs:spring <path-to-repo>        # Spring app: Java or Kotlin, Maven or Gradle
/codebase-docs:java-lambda <path-to-repo>   # AWS Lambda functions in Java or Kotlin, no Spring app
```

Several paths document several services as one system. `-o <folder>` picks the output folder.

**Follow-up questions:** ask them in plain words in a session in the repo, or with `/codebase-docs:ask <question>`.
A hook runs a local lookup in `codebase-docs/.work/graph.json` first and adds what the question names to the prompt:
the classes, routes and tables, the doc pages that mention them, their callers and calls, and the source of the
methods it names. Claude can then answer at once instead of searching the code.

Why that saves tokens: one prompt you type can become several requests to the model. The model cannot open files
itself, so each time it wants to search, grep or read a file, Claude Code runs that step and sends a new request.
Every request carries your whole setup again (system prompt, tool definitions, plugins, CLAUDE.md, memory: about
40k tokens on a typical setup) plus the conversation so far, files read included. Without prompt caching each
request is paid in full. Measured on the mock repo, one question, `claude -p`:

| | Requests | Input tokens |
|---|---|---|
| No hook: search, read, grep, read, then answer | 5 (39k, 44k, 47k, 50k, 52k) | 233k |
| Hook: the lookup comes with the question, then answer | 1 (39k setup + 3k lookup) | 42k |

That was one question on Haiku. On a real repo with Sonnet the saving is smaller: Sonnet checks the source anyway.
Measured on 2026-12-24 at commit 8b8809f (Claude Code 2.1.358), 22 questions about the Shopizer example, 3 runs each
with the plugin and without, every answer right in both: 4.2 requests a question with the hook against 5.2 without,
25% fewer input tokens, and 21% less billed with prompt caching. It saves most where a flow in the docs matches the
question. Details and per-run data: [evals/lookup/RESULTS.md](evals/lookup/RESULTS.md).

The hook does the searching locally, for free, before the first request, so the setup is paid once instead of once
per search step. It adds nothing to a prompt that is not a question or finds no docs; `CODEBASE_DOCS_LOOKUP=off`
turns it off.

The lookup matches words, not meaning: the question's words against the names in the code, and against the docs
pages, whose plain-English lines cite the classes they describe ("log in" finds the login API through them). Bad
wording costs the saving, not more: a question that names something found answers in 1 request; one that half-matches
took 3 on the mock repo (130k); one whose words neither the code nor the docs use (a synonym such as "buying" for
orders, an in-house abbreviation) adds nothing, and Claude searches as it would without the plugin (5 requests,
227k). Naming the class, route or table in the question gets the 1-request answer. Docs in another folder (`-o`): `/codebase-docs:ask` runs the lookup as one command instead (one more
request). The conversation itself is still resent with each request and grows with each question: `/clear` before a
new topic.

**What you get:** `<repo>/codebase-docs/`, which git ignores. Start at `0-overview.md` and read 0-4 in order
(overview, architecture, data model, flows, risks); look things up in `5-api.md`, `6-integrations.md` and
`reference/`. Diagrams are Mermaid: GitHub and GitLab draw them, VS Code needs a Mermaid preview extension.

**What it costs and sends:** the analysis runs locally and is free. One model call, made by a Claude Code subagent
on your session's model, writes the explanations; no API key is needed. It sends a digest of the code plus source
excerpts (`codebase-docs/.work/prompt.md`, readable before the call), as any Claude Code session reading that code
would. Config values are never read, only key names. A 111-file app used about 130k tokens in the subagent.

## Examples

Each is the folder the skill wrote for a public repo, copied unchanged (see [examples/](examples/)):

- **[Shopizer](examples/shopizer/codebase-docs/0-overview.md)** (`/codebase-docs:spring`): an open-source Spring
  Boot e-commerce platform, 1,204 Java files, 315 entry points. The prompt was cut to fit (`--max-input 150000`,
  297k real tokens), so the model read 76 of the 312 longer methods behind the endpoints that change data; the risks page
  names the biggest ones it did not read, and the tables list every endpoint and entity. Of 328 names cited, 327 were
  found; the other is `OrderStatus.valueOf`, which Java adds to every enum.
- **[serverless-graalvm-demo](examples/serverless-graalvm-demo/codebase-docs/0-overview.md)**
  (`/codebase-docs:java-lambda`): an AWS sample, four Java Lambda functions behind API Gateway storing items in
  DynamoDB through the low-level client, deployed with CDK. The table's key and attributes are inferred from the
  code's writes. Of 127 names cited, 122 were found; the 5 not found are four DynamoDB API operation names and a
  build output path.

Every name the model cites is checked against the code; names it invented are marked "(not found in code)" in the
pages and listed in `.work/citations.md`.

Against plain Claude writing the same pages, measured on 2026-12-24 at commit a7fec92 (Sonnet, Shopizer, 3
generations each): a fifth of the cost without prompt caching ($1.57 against $8.18; with caching $1.52 against
$1.88), no invented names in either, and both doc sets answered all 22 test questions. Details:
[evals/generate/RESULTS.md](evals/generate/RESULTS.md).

## Contributing

Bugs and ideas: open an [issue](https://github.com/chuanshaof/codebase-docs/issues). Code: fork and open a pull
request. [CONTRIBUTING.md](CONTRIBUTING.md) says where a change goes and how to test it; never share code from a
private codebase in an issue.

Licensed under [MIT](LICENSE).

## How it works

The tool builds a knowledge graph of the code **locally**, then hands a model one compact digest in **one call**.
The model never reads the raw repo and never runs an agent loop, which re-sends its context on every turn and is
expensive without prompt caching. The rest of this page is for people changing the tool or running the scripts
without Claude Code. To add a stack, see [CONTRIBUTING.md](CONTRIBUTING.md).

### Pipeline

```
Java repo ──(1) extract.py──> graph.json ──(2) report.py──> digest.md ──(3) ask.py──> answer.md ──(4) docs.py──> docs/
             tree-sitter, local      queryable graph     flows + catalog,    one API call,       folder of docs
                                                         token-budgeted      cost-capped         for people
```

Stages 1, 2 and 4 run locally and cost no tokens. Stage 3 is the only paid step. Two local checks
follow: `docs.py` checks every name the model cites against the graph (`citations.md`), and
`deskcheck.py` tests whether a fresh reader can answer real questions from `docs/` alone.
**What you read is `docs/`.** `graph.json`, `digest.md` and `prompt.md` are inputs for the model. The skills put
the docs straight in the output folder and these working files in its `.work/` folder, out of sight.

## Layout

```
codebase_docs/core/     stages 2-4 and the checks: graph.json -> digest, prompt, docs. Shared by every stack.
codebase_docs/spring/   stage 1 for Spring: Java and Kotlin repo -> graph.json (the Java front end)
codebase_docs/java_lambda/  stage 1 for Java Lambda: the same front end, Lambda wording in rules.py
skills/spring/          the /codebase-docs:spring skill (SKILL.md, setup.sh shared by every skill)
skills/java-lambda/     the /codebase-docs:java-lambda skill
skills/ask/             the /codebase-docs:ask skill: follow-up questions, answered from the docs and core/lookup.py
hooks/                  the follow-up hook: runs core/lookup.py on a question asked in a repo with docs
tests/<stack>/          selfcheck.py and the mock repos it runs on
```

`graph.json` is the contract between a stack and the core: a stack writes it, and names itself in
`meta.stack` so the core can load its `rules.py` (annotations, naming, wording). The core holds no
Spring knowledge. [CONTRIBUTING.md](CONTRIBUTING.md) has the steps for a new stack and the graph fields.

### Stage 1: `codebase_docs/spring/extract.py`: parse and resolve

- Parses every `.java` and `.kt` file with tree-sitter (Kotlin through `codebase_docs/spring/kotlin.py`: classes,
  objects, companions, constructor injection, top-level functions; Kotlin and Java calls resolve
  across each other). No compile is needed, no dependency jars, and a broken
  build still works. Files with syntax errors are reported and give a partial graph.
- **Nodes:** types (class, interface, enum, record, nested), methods, inherited framework methods
  (for example `OrderRepository.save` from `JpaRepository`), and external collaborators called through
  fields (`RestTemplate`, `KafkaTemplate`, `JdbcTemplate`...).
- **Edges:** `extends`, `implements`, `has_field`, `calls`, `instantiates`, `overrides`.
- **Call resolution:** finds the receiver type from locals, parameters, fields (including
  superclasses and outer classes), `var` initializers, chained project calls, static imports and
  nested types. Calls on JDK types (String, collections, BigDecimal) are classed as noise.
- **Semantics:** role (controller, service, repository, entity, ...), entry points (HTTP with full
  path and verb, `@Scheduled`, Kafka/Rabbit/JMS/SQS listeners, `@EventListener`, `main`, servlets,
  `MessageListener`, Quartz `Job`, `CommandLineRunner`), repository-to-entity-to-table mapping, raw SQL
  tables, `@Value`/`@ConfigurationProperties` keys, Maven/Gradle modules and dependencies.
- **Several repos as one system:** `extract.py repoA repoB ...` prefixes files with the repo name and
  links the repos: Feign clients and literal URLs in RestTemplate/WebClient calls to the endpoint they
  hit, Kafka/Rabbit/JMS/SQS sends to the listener on that topic. Unmatched outside calls are listed.
- **AWS:** Lambda handlers (`RequestHandler`, `RequestStreamHandler`) are entry points; so is any method the
  deploy config names as a handler (`Handler:` in SAM/CloudFormation, `handler:` in serverless.yml, `handler =` in
  Terraform, `.handler("...")` in CDK), with its function name. Handlers named there but missing from the code are
  reported. AWS SDK clients (`S3Client`, `AmazonSQS`...) are integrations wherever they are held: field, local or
  parameter. DynamoDB entities, keys and reads/writes (SDK v1 mapper, v2 enhanced client) show up as data; with the
  low-level client, the table comes from the request's `.tableName(...)`: a literal, a constant, or
  `System.getenv("X")`, shown as `${X}` (the value is set at deploy time and not read). The item structure is
  inferred from the writes: keys from `.key(Map.of(..))`, attributes and their types from `Map.of`/`put` with
  `AttributeValue`, also in helpers the writer calls. It lists only what this code writes. Deploy setup that
  creates a table (CDK `TableProps.tableName`) is not counted as data access.
- **History and pin:** records the analysed commit, branch, dirty state, Java/Spring Boot/Kotlin
  versions, and change hotspots (files with most commits and fix commits in 12 months). A shallow
  clone gets a warning: no hotspots without history.
- **Config files:** only the keys of `application*.yml/.properties` are read. Values are never read,
  so secrets cannot reach the digest. Three exceptions: a Lambda `handler` value in deploy config is matched against the
  classes in the code, and only a match is kept; a database connection string or driver class keeps only the
  database type (MySQL, H2...), never a host, user or password; a deploy-template parameter with allowed values (one
  codebase deployed once per value) keeps the values and the names of what each value deploys, never network ids.
- **Report:** prints the call resolution rate, the top unresolved receivers and parse errors. It
  warns when there are no entry points or when resolution is below 70%.
- **Other Java frameworks:** all framework knowledge sits in the tables at the top of the file
  (`ROLE_ANNOTATIONS`, `HTTP_VERBS`, `TRIGGERS`, `ENTRY_SUPERTYPES`, `LAMBDA_SUPERS`). Add a Java
  framework there; another language is a new stack (see [CONTRIBUTING.md](CONTRIBUTING.md)).

### Stage 2: `codebase_docs/core/report.py`: flows and digest

`digest.md` has these sections, in order of value:

1. Overview: modules, dependencies, config keys.
2. Entry point table.
3. **Flows**: a call tree from each entry point. Plain getters and logging are hidden; one that reads data,
   calls a method that does, or has more than a few steps is shown. Plain setters show only
   when they set a constant, so state changes such as `Order.setStatus(OrderStatus.PAID)` show and
   mapper copies such as `setX(src.getX())` do not. Each line carries its DB table, SQL (including
   `@Query`), external call with its first argument (topic, SQL, URL), and `@Transactional`. An
   interface with one implementation is shown through that implementation. One with 2 or 3 lists
   them all, and a generic base interface with more lists their names only. Each subtree is printed
   once in the whole digest; later uses say `(see above)`.
4. Data and integrations: entities and tables, raw SQL tables, external systems, and the field names of the tables, most linked
   first, in up to a tenth of `--budget`.
5. Type catalog: signatures, first line of javadoc, enum values, `@Profile`/`@Conditional*`. Types
   are ranked by connectivity, and the least connected are cut first when `--budget` runs out.
6. Health: possibly unused types and methods, hotspots, analysis gaps. The gaps tell the LLM where
   the graph is blind.

**Budget:** flows get 80% of `--budget`, less the small sections. If they don't fit, the depth goes
down, then the last flows are dropped; dropped flows stay in the entry-point table. When that happens,
the report prints the `--budget` that gives full flows.

### Stage 3: `codebase_docs/core/ask.py`: one LLM call

- Sends the full digest plus source excerpts in one request. The answer is content only, in labelled
  fields marked `=== name ===` (`core/answer.py`): short texts, lists and `Key: value` lines for the
  overview, architecture, data story, flows and risks, plus one line per controller and per entity. No headings,
  tables or drawings: stage 4 lays out the pages. It must not repeat what the tables already list.
- `--max-input N` cuts digest and source only as far as needed to fit N tokens (estimated at 4 characters each); the
  skills use it. `--digest-tokens N` cuts the digest alone.
- **Excerpts:** entry-point handlers first, up to 30% of `--source-tokens`; then the methods behind entry points that
  change data, those that call the most methods that do something first. The risks page names the longer ones left out.
- **Dry run by default:** writes `out/prompt.md`, which is exactly what would be sent, source code
  included. It counts input tokens and prints the worst-case cost. The count is exact with an API key
  (`count_tokens`, free, which sends the prompt to the API) and an estimate without one.
- **`--send`** makes the call only if the worst case is under `--max-cost` (default $3). It streams,
  uses server-side refusal fallbacks (`fallbacks: "default"`), and warns if the answer was cut off.
- Default model `claude-sonnet-5-5`, effort `high`, `--max-output 64000`. Prices are in `PRICES`
  (as of 2026-11); check them.
- With `--send`, saves `out/answer.md` and runs stage 4.

### Stage 4: `codebase_docs/core/docs.py`: docs for people

Writes `docs/` with 7 linked files plus `docs/reference/`. Diagrams are Mermaid: GitHub and GitLab draw them; in VS Code install a Mermaid preview extension. The number is the reading order: read 0-4 top to bottom,
then use 5-6 and `reference/` to look things up. The data model comes before the flows because the flows name its tables, and because people new to a codebase first ask which class stands for a business concept (Sillito et al., FSE 2006).

| File | Content | Source |
|---|---|---|
| `0-overview.md` | what it is, stack, how it is built, where to start | answer + build facts |
| `1-architecture.md` | diagram of how a request moves through the layers, with one real request traced class by class; the layers drawn as a stack with one line each, shared concerns (security, errors, caching), where each feature lives, the files to open first | answer + graph |
| `2-data-model.md` | what to understand first about the data, in a few sentences, and a picture of the tables they name; then, folded for looking up, entities by business area (from their packages; where one package holds them all, from how they point to each other): per area its picture and its entities with their tables; small tables listed inside the one they belong to, join tables drawn as links, links known only from an id field dotted, embedded classes with the tables that hold them; tables with no entity class (with the item structure the code writes) | answer (the story, one line per entity) + graph |
| `3-flows.md` | the main flows step by step, each with a call diagram and the tables it writes | answer + graph |
| `4-risks.md` | ranked risks, questions for the previous team, where the code breaks its own pattern, possibly unused code | answer + graph |
| `5-api.md` | endpoints grouped by business area, one row each: endpoint, tables it changes, handler | graph (+ one line per controller) |
| `reference/api.md`, `reference/data-model.md` | the dictionary: per endpoint tables written and read, outside systems, classes it goes through; per entity fields, relations, enum values, queries | graph |
| `6-integrations.md` | outside calls, listeners and jobs, config keys | graph |

Without `--answer` it still writes every file: the tables are complete, the explanations are left out.

With `--answer`, every name the model writes in backticks (class, method, path, table, config key,
file) is checked against the graph (`codebase_docs/core/cite.py`), including names the code holds only as text:
short string literals without spaces (deploy ids, environment variable names, routes) and library constants. Names not in the code are marked
"(not found in code)" in the docs and listed in `citations.md` next to `graph.json` (never inside the docs).

### Check: `codebase_docs/core/deskcheck.py`: can someone learn the system from the docs?

1. `deskcheck.py out/graph.json` makes questions from the graph whose answers are known, and writes
   `deskcheck-prompt.md` (the docs plus the questions).
2. A fresh reader (the API, or a subagent with no other context) answers from that file only and
   writes `GAP: ...` lines where the docs were silent.
3. `deskcheck.py out/graph.json --grade answer.md` counts the classes and tables named against the
   graph and writes `deskcheck.md`: hits, misses and the gaps. The gaps say what the docs or the task
   in `ask.py` should cover better.

It looks for the docs in `docs/` next to the graph. A skill's output folder keeps the graph in `.work/` and the
pages one level up: there, add `--docs <out>` (`deskcheck.py <out>/.work/graph.json --docs <out>`).

## How the docs are made, step by step

Nothing in `docs/` is edited by hand. Every file comes from the scripts and one model answer.

1. **`extract.py`** parses the Java repo into `graph.json` (types, methods, calls, tables). Local, no LLM.
2. **`report.py`** condenses the graph into `digest.md`: entry points, call trees, data, type catalog. Local.
3. **`ask.py`** builds `prompt.md`: the digest, the most important source methods, and the task.
   The task asks for the content fields listed in `core/answer.py`, each marked `=== name ===`: the
   overview, architecture, data story, flows and risks, one line per controller and one line per entity. Without `--send` no model call is made (with an API key set,
   the prompt still goes to the free `count_tokens` endpoint).
4. **The one model call** reads `prompt.md` and writes `answer.md`.
   - With an API key: `ask.py --send` makes the call and saves `answer.md`.
   - Without one (how the samples were made): a fresh Claude Code subagent with no other context
     is told to read only `prompt.md` and write its answer to `answer.md`. It reads the file in pages,
     so it stands in for the API call but is not identical to it.
     `--max-input` sizes the prompt for its context, and `ask.py` prints the pieces to read, all in one step: each
     further step sends everything read so far again.
5. **`docs.py`** writes `docs/` from `graph.json` plus `answer.md`.
   - Tables (endpoints, entities, fields, config keys, unused code) come from the graph.
   - The model's fields are placed under headings, numbers, tables and diagrams that `docs.py` makes. A missing
     field leaves its section out, and `docs.py` names it in a warning.
   - File numbers, page titles and the "Read in order / Look up" links come from `docs.py`.

To change how the docs look, change `docs.py` and rerun it on the saved `answer.md`: no new model call. To
change what the model writes, change the fields in `core/answer.py`. Do not edit `docs/`: the next run
overwrites it.

Stand-in prompt for step 4 when there is no API key (paste into Claude Code):

```text
You are standing in for a single LLM API call. Your only input is <path>/prompt.md.
The text after <!-- system --> is your system instructions; the text after <!-- user --> is the request.
Read the whole file with the Read tool, in pages of 1,000 lines. Read nothing else: no other files,
searches, commands or browsing. Follow the instructions and the task exactly, including the
=== field === marker lines. Write only your answer to <path>/answer.md.
```

Then run `python codebase_docs/core/docs.py <path>/graph.json --answer <path>/answer.md`.

## Tested on

Source only, never built. The rate counts production code; test code is reported apart.

| Repo | Files | Calls classified | Entry points | Full-depth flows need |
|---|---|---|---|---|
| spring-petclinic | 50 | 97% | 18 | fits in 30k (3.7k tokens) |
| shopizer (commit 6a4a0a6) | 1,204 | 99% | 315 | `--budget 80550` (full digest about 200k) |
| spring-petclinic-kotlin | 38 `.kt` | 90% | 19 | fits in 30k |
| serverless-graalvm-demo (java-lambda, commit 8146742) | 17 | 99% | 4 functions + CDK app | fits in 30k (8.8k tokens) |
| aws-lambda-developer-guide `sample-apps/java-events` (java-lambda) | 18 | 100% | 15 | fits in 30k (4.6k tokens) |
| aws-lambda-developer-guide `sample-apps/s3-java` (java-lambda) | 4 | 100% | 1 | fits in 30k (2.2k tokens) |

Desk check of the generated docs: petclinic 7/7 classes and 3/3 tables named, 12 gaps; shopizer
10/24 classes and 5/14 tables, 13 gaps (flows outside the documented few, truncated table lists).

"Classified" includes calls the tool marks as library noise. Links between project classes were not
hand-checked against the source.

## Run

```sh
python -m venv .venv && .venv/Scripts/pip install -r requirements.txt   # Windows path; bin/ on Linux/mac
.venv/Scripts/python codebase_docs/spring/extract.py <path-to-java-repo> -o out/graph.json
.venv/Scripts/python codebase_docs/core/report.py out/graph.json --budget 30000 --depth 8
.venv/Scripts/python codebase_docs/core/ask.py out/graph.json --repo <path-to-java-repo>          # dry run: cost, out/prompt.md
.venv/Scripts/python codebase_docs/core/ask.py out/graph.json --repo <path-to-java-repo> --send   # the paid call -> out/answer.md, out/docs/
.venv/Scripts/python codebase_docs/core/docs.py out/graph.json [--answer out/answer.md]   # docs/ only, free
.venv/Scripts/python tests/spring/selfcheck.py      # checks against tests/spring/mock-project/ + mock-notifier/ (no API call)
.venv/Scripts/python tests/java_lambda/selfcheck.py # checks against tests/java_lambda/mock-lambda/ (no API call)
.venv/Scripts/python codebase_docs/java_lambda/extract.py <path-to-lambda-repo> -o out/graph.json   # Lambda wording in the docs
.venv/Scripts/python codebase_docs/spring/extract.py <repoA> <repoB> -o out/system/graph.json   # several repos as one system
.venv/Scripts/python codebase_docs/core/deskcheck.py out/graph.json [--grade out/deskcheck-answer.md]
```

`tests/spring/mock-project/` is a test fixture for `selfcheck.py`, not an example (for that, see
Shopizer above). It is a stand-in Spring Boot order service. It has REST, a webhook, Kafka in and out,
a scheduler, JPA plus raw JDBC, a REST client, mail, an interface with 1 and with 2 implementations,
a legacy servlet, a static import, a logger, a JPQL `@Query`, a `catch` and dead code, a Lambda
handler, DynamoDB entities and a Feign client. `tests/spring/mock-notifier/` is a second service (Java and Kotlin)
that the first calls over HTTP and Kafka, for the multi-repo checks. `tests/java_lambda/mock-lambda/` is two Lambda
functions with a SAM template: an SQS handler, a plain-class handler named only in the template, S3 and SNS clients
in a local and a parameter, a DynamoDB table, and a handler the template names that the code no longer has.

## Known limits (static analysis)

- No Spring wiring: the graph cannot see which `@Profile` bean is live, `@Bean` factory methods, or
  XML config. Calls through reflection or AOP are not visible.
- The types of lambda parameters are not inferred (`items.forEach(i -> i.getSku())`). Calls on the
  results of inherited framework calls (`findById(id).orElseThrow()...`) are not followed. Both show
  up in "Analysis gaps".
- Calls on the results of library calls (`StringBuilder` chains, streams) and unqualified calls in a
  file with a library `import static ...*` are treated as library noise without checking.
- SQL tables come from regexes on string literals, followed through constants, fields, enum constants and `+` in Java
  and Kotlin. Not read: SQL in XML (MyBatis mappers, JPQL `@NamedQuery`), in config or `.sql` files, or assigned in a
  constructor or static block. `extract.py` warns when most data access classes end up with no table.
- Lambda: event sources, IAM and environment values (bucket, queue and topic names) are deploy-time and not read,
  so the docs show which AWS service a function calls, not which bucket or queue. A handler named in deploy config
  by a non-literal (`!Sub`, a variable) is not found. Python and Node handlers are listed as outside the code.
- Token counts are estimated as chars/4; the real count of a prompt full of code can be about twice that.

## Existing tools (researched 2026-12)

| Tool | What it is | Why not used as-is |
|---|---|---|
| [jQAssistant](https://github.com/jQAssistant) | Scans Java/Maven into Neo4j and is queried with Cypher | Needs a working Maven build and Neo4j. It has no flows or LLM digest. Strong for ad-hoc queries later. |
| [GitNexus](https://cdn.jsdelivr.net/gh/abhigyanpatwari/GitNexus@main/README.md) | Code graph plus MCP server, with call chains and impact analysis | PolyForm **Noncommercial** licence: check before use at work. It is MCP-based, so an agent queries it many times. |
| [code-graph-rag](https://github.com/oc-andrey-zaharov/codegraph-core) | Tree-sitter, Memgraph, MCP; Java supported | Needs a graph DB server. It is built for agent queries, not one pass. |
| [codegraph (optave)](https://github.com/optave/ops-codegraph-tool/wiki) | Tree-sitter into SQLite, 34 languages | Generic. It has no Spring roles, endpoints or flows. |
| [Codebase-Memory (paper)](https://arxiv.org/abs/2603.27277) | Tree-sitter into SQLite, exposed through MCP | Same agent-loop model. |
| [AST graphs vs LLM-built graphs (paper)](https://arxiv.org/abs/2601.08773) | Benchmark on Java repos | Evidence for this design: the deterministic AST graph was more complete and cost about $0.32 against $6.80 for the LLM-built one. |

The existing tools solve "let an agent query the code". This tool solves "pre-digest everything
so one call can explain it". The graph is plain JSON, so it can still be loaded into Neo4j or
SQLite later.

`--send` needs `ANTHROPIC_API_KEY`. The key Claude Code uses works. It sends your source code to the
Anthropic API, so check `out/prompt.md` and your company's rules first.

Dry-run sizes: mock about 6k tokens, petclinic about 11k, shopizer about 302k input tokens (about $1.24
worst case on Sonnet 5.5). These are chars/4 estimates; no paid call has been tested yet.
