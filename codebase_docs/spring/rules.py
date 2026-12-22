"""What the shared core needs to know about Spring code (Java, Kotlin): names, conventions and wording.

The core loads this file through `meta.stack` in graph.json (see core/report.py load_rules). A new stack copies it
to codebase_docs/<stack>/rules.py and fills in its own values; every name here is read by the core.
"""
import re

# --- the prompt (core/ask.py) and page text (core/report.py, core/docs.py)
LANGUAGES = {'java': 'Java', 'kt': 'Kotlin', 'kts': 'Kotlin'}  # file extension -> language: "N source files (Java)"
PROMPT_STACK = 'Java (Maven, Spring)'  # "onboarding onto a ... codebase"
PROMPT_PROJECT = 'Java project'  # "the way a developer reads a new ..."
DATA_ACCESS_HOW = 'repository calls, SQL, JPA cascades, generic base services resolved'
NOT_VISIBLE = 'Spring wiring, reflection, AOP, XML config'  # analysis gaps
UNUSED_CAVEAT = 'reflection, Spring wiring, templates and config'  # "check ... before deleting"
# entity annotation -> kind: "N entities (JPA)"; only the kinds the code uses are named
ENTITY_KINDS = {'Entity': 'JPA', 'Embeddable': 'JPA', 'Document': 'document store', 'DynamoDBTable': 'DynamoDB',
                'DynamoDbBean': 'DynamoDB', 'DynamoDbImmutable': 'DynamoDB'}
NO_TABLE = '- (no @Table)'
QUERY_SOURCES = 'SQL, JPQL and DynamoDB calls'  # "Tables used from ..."
KEYS_LABEL = 'DynamoDB keys'  # an entity's 'keys' field
STORE_OPS = {'DYNAMODB': 'DynamoDB'}  # sql op prefix -> store name; any other op is raw SQL
# library types that never leave the process: not "calls outside" in a flow (Spring wiring, security, caches, JDK)
IN_PROCESS = re.compile(r'^(org\.springframework\.(context|core|beans|security|cache|boot\.test)\.|java\.|javax\.cache\.|jakarta\.cache\.'
                        r'|ThreadLocal$)')
VERSIONS = {'java': 'Java', 'spring_boot': 'Spring Boot', 'kotlin': 'Kotlin'}  # build module key -> name

# --- naming conventions
ACCESSOR = re.compile(r'^(get|is|has)[A-Z]')  # getters: hidden from flows
SETTER = re.compile(r'^set[A-Z]')
# setter args worth showing: constants (state transitions like setStatus(OrderStatus.PAID)), not copies like setX(src.getX())
CONST_ARGS = re.compile(r'^\((?:[A-Z]\w*\.[A-Z][A-Z0-9_]*|true|false|null|-?[\d.]+[LlFfDd]?|"[^"]*")\)$')
SOURCE_EXTS = ('java', 'kt', 'kts')  # source and build-script files; a cited `Name` may be Name.java
PACKAGE_PREFIX = 2  # package parts before the business area: com.company
TEST_FILE = re.compile(r'(^|/)src/test/')  # a file only the tests use, such as their config
MODULE_DIR = '/src/'  # a module's files sit under <module>/src/

# --- annotations
FLOW_TAGS = ('Transactional', 'Async', 'Cacheable', 'Retryable', 'PreAuthorize', 'Secured')  # shown on flow lines
CONDITION = re.compile(r'^(Profile|Conditional\w*)$')  # the class is live only under a profile or condition
BEAN_CHOICE = re.compile(r'^(Profile|Primary|Qualifier|Conditional\w*)$')  # which bean is live depends on these
PRE_HANDLERS = {'ModelAttribute'}  # methods run before every HTTP handler of their class

# --- persistence
RELATIONS = {'OneToMany', 'OneToOne', 'ManyToOne', 'ManyToMany'}
NOT_STORED = {'Transient', 'transient', 'DynamoDBIgnore', 'DynamoDbIgnore'}  # annotations and Java's own modifier: a field the class fills in memory: no column, no link
RELATION_KIND = {'OneToOne': 'one', 'ManyToMany': 'many'}  # what a field's type alone does not tell
CASCADE_SAVE = re.compile(r'CascadeType\.(ALL|PERSIST|MERGE)')
CASCADE_DELETE = re.compile(r'CascadeType\.(ALL|REMOVE)|orphanRemoval\s*=\s*true')
REPO_BASES = {'JpaRepository', 'CrudRepository', 'PagingAndSortingRepository', 'ListCrudRepository', 'ListPagingAndSortingRepository',
              'MongoRepository', 'ReactiveCrudRepository', 'R2dbcRepository', 'JpaSpecificationExecutor', 'Repository'}
