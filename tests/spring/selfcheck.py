#!/usr/bin/env python3
"""Run both stages on mock-project and assert the facts a reader of the digest needs. Exit 1 on failure."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent  # tests/spring: this file and its mock repos
ROOT = HERE.parents[1]
CORE = ROOT / 'codebase_docs' / 'core'  # graph -> digest, prompt, docs: same for every stack
STACK = ROOT / 'codebase_docs' / 'spring'  # repo -> graph for Spring (Java, Kotlin)
REF = {'api.md': 'reference/api.md', 'data-model.md': 'reference/data-model.md'}


def read_docs(folder):
    """Each page, followed by its reference counterpart (the full detail moved there), keyed by page name."""
    pages = {re.sub(r'^\d+-', '', p.name): p.read_text('utf-8') for p in Path(folder).glob('*.md')}  # 3-flows.md -> flows.md: checks survive a reorder
    for page, ref in REF.items():
        if (Path(folder) / ref).exists():
            pages[page] = pages.get(page, '') + '\n' + (Path(folder) / ref).read_text('utf-8')
    return pages
MOCK = HERE / 'mock-project'

# a hand-written answer in the field format the task asks for: every field, so layout and checks see them all
ANSWER = """=== overview.one_line ===
ONE-LINE
=== overview.what_it_does ===
README-TEXT, see `OrderServiceImpl.placeOrder` and `OrderServiceImpl.refundEverything`, start at `src/.../domain/Order.java`, not `src/.../Nope.java`
=== overview.users ===
- Shoppers: place orders
=== overview.called_by ===
shop front end
=== overview.system ===
the order service
=== overview.uses ===
- Database: PostgreSQL
- Payments: a card gateway
=== overview.features ===
- orders
=== overview.terms ===
- Facade: TERM-TEXT
=== overview.modules ===
- shop-orders: the order service
=== overview.start_files ===
- src/.../domain/Order.java: the central entity
=== architecture.summary ===
ARCH-TEXT
=== architecture.layers ===
- Controllers: take requests in `com.acme.shop.web` and call services.
=== architecture.cross_cutting ===
- Security: none found
=== architecture.feature_map ===
- Orders: `OrderController`, `OrderServiceImpl`
=== architecture.exceptions ===
- `OrderController.rounding` skips the service.
=== data.story ===
- STORY-TEXT: an `Order` is made of `OrderItem` lines.
=== flows ===
Flow: Placing an order
Trigger: `POST /api/orders` -> `OrderController.create`
Steps:
1. FLOW-TEXT `OrderServiceImpl.placeOrder`
Writes: orders
=== risks ===
Risk: RISK-TEXT
Where: `OrderServiceImpl.placeOrder`
Why: money is rounded twice
=== risks.questions ===
- Who uses the legacy servlet?
=== controllers ===
- OrderController: CTRL-NOTE
=== entities ===
- Order: ENT-NOTE
"""


def make_history(dst):
    """Copy the mock into a throwaway git repo with two commits, so history checks never depend on this repo's own git."""
    shutil.copytree(MOCK, dst)
    g = lambda *a: subprocess.run(['git', '-C', dst, '-c', 'user.name=selfcheck', '-c', 'user.email=selfcheck@example.invalid', *a],
                                  check=True, capture_output=True)
    g('init', '-q')
    g('add', '-A')
    g('commit', '-q', '-m', 'initial import')
    svc = Path(dst) / 'src/main/java/com/acme/shop/service/InventoryService.java'
    svc.write_text(svc.read_text('utf-8') + '\n// selfcheck edit\n', 'utf-8')
    g('commit', '-q', '-am', 'fix: stock check off by one')


with tempfile.TemporaryDirectory() as d:
    MOCK_GIT = str(Path(d) / 'mock')
    make_history(MOCK_GIT)
    graph, digest, small = Path(d) / 'graph.json', Path(d) / 'digest.md', Path(d) / 'small.md'
    subprocess.run([sys.executable, STACK / 'extract.py', MOCK_GIT, '-o', graph], check=True, capture_output=True)
    subprocess.run([sys.executable, CORE / 'report.py', graph, '-o', digest], check=True, capture_output=True)
    run_small = subprocess.run([sys.executable, CORE / 'report.py', graph, '-o', small, '--budget', '1500'],
                               check=True, capture_output=True, text=True)
    g = json.loads(graph.read_text('utf-8'))
    md = digest.read_text('utf-8')
    small_md = small.read_text('utf-8')
    env = {k: v for k, v in __import__('os').environ.items() if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN')}
    run_ask = subprocess.run([sys.executable, CORE / 'ask.py', graph, '--repo', MOCK], env=env,
                             check=True, capture_output=True, text=True)
    prompt = (Path(d) / 'prompt.md').read_text('utf-8')
    answer = Path(d) / 'answer.md'  # a hand-written answer in the format the task asks for
    answer.write_text(ANSWER, 'utf-8')
    run_docs = subprocess.run([sys.executable, CORE / 'docs.py', graph, '--answer', answer, '-o', Path(d) / 'docs'],
                              check=True, capture_output=True, text=True)
    docs = read_docs(Path(d) / 'docs')
    sys.path.insert(0, str(CORE))
    import docs as docs_py
    import diagrams as diagrams_py
    (Path(MOCK_GIT) / 'codebase-docs').mkdir()  # docs inside the repo: elided paths become links
    (Path(MOCK_GIT) / 'copy' / 'codebase-docs').mkdir(parents=True)  # docs copied deeper: the repo's files are not next door
    deep_link = getattr(docs_py, 'linked', lambda *a: '')('README.md', Path(MOCK_GIT) / 'copy' / 'codebase-docs')
    handler_link = getattr(docs_py, 'code_name', lambda *a: '')('OrderController.create', 'src/main/java/com/acme/shop/domain/Order.java', 12, 2)
    path_link = getattr(docs_py, 'full_paths', lambda *a: '')('`src/.../domain/Order.java`', {t['file'] for t in g['nodes'] if t.get('file')}, Path(MOCK_GIT) / 'codebase-docs')
    # two repos of one system, linked by a Feign call and a Kafka topic
    shutil.copytree(HERE / 'mock-notifier', Path(d) / 'mock-notifier')
    multi_graph = Path(d) / 'multi' / 'graph.json'
    run_multi = subprocess.run([sys.executable, STACK / 'extract.py', MOCK_GIT, Path(d) / 'mock-notifier', '-o', multi_graph],
                               check=True, capture_output=True, text=True)
    subprocess.run([sys.executable, CORE / 'docs.py', multi_graph], check=True, capture_output=True)
    mg = json.loads(multi_graph.read_text('utf-8'))
    mdocs = read_docs(multi_graph.parent / 'docs')
    mpages = {re.sub(r'^\d+-', '', p.name): p.read_text('utf-8') for p in (multi_graph.parent / 'docs').glob('*.md')}  # readable pages alone
    mnames = sorted(p.name for p in (multi_graph.parent / 'docs').glob('*.md'))  # the stripped keys above hide numbering
    # desk check: questions from the graph, a docs-only answer, graded against the graph
    run_desk = subprocess.run([sys.executable, CORE / 'deskcheck.py', multi_graph], capture_output=True, text=True)
    desk_prompt = (multi_graph.parent / 'deskcheck-prompt.md').read_text('utf-8') if run_desk.returncode == 0 else ''
    (multi_graph.parent / 'answer-desk.md').write_text(
        '## Q1\n`PaymentWebhookController` calls `PaymentService`, which saves to `OrderRepository` (table `orders`).\n'
        'GAP: the docs do not say what happens after the payment event is published\n'
        '## Q4\n`OrderExpiryJob.run` calls `OrderService.expireStale`, `OrderRepository`, `orders`.\n', 'utf-8')
    run_grade = subprocess.run([sys.executable, CORE / 'deskcheck.py', multi_graph, '--grade', multi_graph.parent / 'answer-desk.md'],
                               capture_output=True, text=True)
    desk = (multi_graph.parent / 'deskcheck.md').read_text('utf-8') if run_grade.returncode == 0 else ''
    answer_text = answer.read_text('utf-8')
    citations = (Path(d) / 'citations.md').read_text('utf-8') if (Path(d) / 'citations.md').exists() else ''

def no_git_case():
    """extract.py with no git on PATH: (exit code, the warning names the missing git, no traceback)."""
    with tempfile.TemporaryDirectory() as tmp:
        env = {k: v for k, v in __import__('os').environ.items() if k.upper() != 'PATH'} | {'PATH': tmp}
        r = subprocess.run([sys.executable, '-I', STACK / 'extract.py', MOCK, '-o', Path(tmp) / 'g.json'],
                           capture_output=True, text=True, env=env)
        return r.returncode, 'git is not installed' in r.stdout + r.stderr, 'Traceback' in r.stderr


HIDDEN_LOGIC = {  # logic a name or a declaration elsewhere can hide: SQL in constants, getters that do work
    'com/acme/depot/Tables.java': 'package com.acme.depot;\npublic interface Tables { String PALLETS = "pallets"; }\n',
    'com/acme/depot/PalletDao.java': 'package com.acme.depot;\nimport java.util.List;\npublic interface PalletDao {\n  List<String> getHeavy();\n  String getOne(long id);\n  void setMoved(long id);\n}\n',
    'com/acme/depot/JdbcPalletDao.java': """package com.acme.depot;
import static com.acme.depot.Shared.COUNT_TRUCKS;
import java.util.List;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Repository;
@Repository
public class JdbcPalletDao implements PalletDao {
  private static final String HINT = "delete a row from settings where needed";
  private JdbcTemplate jdbc;
  private String label;
  public List<String> getHeavy() { return jdbc.queryForList(Sql.HEAVY, String.class); }
  public String getOne(long id) { return jdbc.queryForObject("SELECT code FROM " + Tables.PALLETS + " WHERE id = ?", String.class, id); }
  public void setMoved(long id) { jdbc.update(Statement.MOVE.text, id); }
  public int trucks() { return jdbc.queryForObject(COUNT_TRUCKS, Integer.class); }
  public int recent() { return jdbc.queryForObject(Sql.RECENT, Integer.class); }
  public void explain() { log.info(HINT); }
  public int shadowed(String COUNT_TRUCKS) { return jdbc.update(COUNT_TRUCKS); }
  public String getLabel() {

    if (label == null) {

      label = "x";

    }

    return label;
  }
  public String getCopy() { return copy(label); }
  private String copy(String s) { return s == null ? null : s.trim(); }
  public String getSummary() { StringBuilder b = new StringBuilder(); b.append(label); b.append(1); return b.toString(); }
  static class Sql {
    static final String HEAVY = \"\"\"
        SELECT code
        FROM heavy_pallets
        \"\"\";
    static final String RECENT = "WITH recent AS (SELECT id FROM arrivals) SELECT count(*) FROM recent";
  }
  enum Statement {
    MOVE("UPDATE moves SET done = 1 WHERE id = ?");
    final String text;
    Statement(String text) { this.text = text; }
  }
}
""",
    'com/acme/depot/Shared.java': 'package com.acme.depot;\nclass Shared { static final String COUNT_TRUCKS = "SELECT count(*) " + "FROM trucks"; }\n',
    'com/acme/depot/PalletController.java': """package com.acme.depot;
import org.springframework.web.bind.annotation.*;
@RestController
public class PalletController {
  private PalletDao dao;
  @GetMapping("/heavy") public Object getHeavy() { return dao.getHeavy(); }
}
""",
    'com/acme/depot/Drivers.kt': """package com.acme.depot
private const val DRIVERS = "drivers"
private const val FIND_DRIVERS = "SELECT name FROM $DRIVERS WHERE active = 1"
class DriverStore(private val jdbc: org.springframework.jdbc.core.JdbcTemplate) {
    companion object { const val HINT = "delete from hints where needed"; const val ROUTES = \"\"\"SELECT id
        FROM routes\"\"\" }
    fun getDrivers(): List<String> = jdbc.queryForList(FIND_DRIVERS, String::class.java)
    fun routes(): List<String> = jdbc.queryForList(ROUTES, String::class.java)
    fun explainDrivers() { log.info(HINT); println("delete from hinted where needed") }
}
"""}


def hidden_logic_case(files=HIDDEN_LOGIC):
    """({method: its SQL tables}, digest, names of the methods excerpted, extractor output) for a small repo."""
    env = {k: v for k, v in __import__('os').environ.items() if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN')}
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in files.items():
            p = Path(tmp) / 'repo/src/main/java' / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, 'utf-8')
        run = subprocess.run([sys.executable, STACK / 'extract.py', Path(tmp) / 'repo', '-o', Path(tmp) / 'graph.json'],
                             check=True, capture_output=True, text=True)
        subprocess.run([sys.executable, CORE / 'ask.py', Path(tmp) / 'graph.json', '--repo', Path(tmp) / 'repo'],
                       env=env, check=True, capture_output=True)
        nodes = json.loads((Path(tmp) / 'graph.json').read_text('utf-8'))['nodes']
        return ({n['name']: n['sql'][0]['tables'] for n in nodes if n.get('sql')}, (Path(tmp) / 'digest-full.md').read_text('utf-8'),
                set(re.findall(r'^### \S+?#(\w+)\(', (Path(tmp) / 'prompt.md').read_text('utf-8'), re.M)), run.stdout)


TWO_RECEIVERS = {'com/acme/depot/Yard.java': """package com.acme.depot;
import org.springframework.stereotype.Service;
import org.springframework.web.bind.annotation.*;
abstract class Dock { void open() { int a = 1; int b = 2; int c = 3; int d = 4; int e = 5; } }
@Service class NorthDock extends Dock {}
@Service class SouthDock extends Dock {}
@RestController class YardController {
  NorthDock north; SouthDock south;
  @PostMapping("/open") void openAll() { north.open(); ring(); south.open(); }
  void ring() { int a = 1; int b = 2; int c = 3; int d = 4; int e = 5; }
  @PostMapping("/north") void openNorth() { north.open(); }
}
"""}


def shared_base_case():
    """Tables written by one method that saves through two services inheriting the same save(), and by one at the top
    of a long chain of calls that loops."""
    src = """package com.acme.depot;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Service;
import jakarta.persistence.Entity;
@Entity class Bill { Long id; }
@Entity class Stock { Long id; }
interface BillRepository extends JpaRepository<Bill, Long> {}
interface StockRepository extends JpaRepository<Stock, Long> {}
abstract class BaseService<E> {
  private final JpaRepository<E, Long> repository;
  BaseService(JpaRepository<E, Long> repository) { this.repository = repository; }
  public void store(E e) { repository.save(e); }
}
@Service class BillService extends BaseService<Bill> { BillService(BillRepository r) { super(r); } }
@Service class StockService extends BaseService<Stock> { StockService(StockRepository r) { super(r); } }
@Service class Till {
  BillService bills; StockService stocks;
  void sell(Bill b, Stock s) { bills.store(b); stocks.store(s); }
  void a(Bill b) { c(b); } void c(Bill b) { d(b); } void d(Bill b) { e(b); } void e(Bill b) { f(b); } void f(Bill b) { h(b); }
  void h(Bill b) { i(b); } void i(Bill b) { j(b); } void j(Bill b) { a(b); bills.store(b); }
}
"""
    sys.path.insert(0, str(CORE))
    from report import Graph
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'repo').mkdir()
        (Path(tmp) / 'repo/Till.java').write_text(src, 'utf-8')
        subprocess.run([sys.executable, STACK / 'extract.py', Path(tmp) / 'repo', '-o', Path(tmp) / 'g.json'], check=True, capture_output=True)
        G = Graph(json.loads((Path(tmp) / 'g.json').read_text('utf-8')), include_tests=False)
        return [docs_py.reach(G, next(i for i in G.methods if f'.Till#{m}(' in i))[0] for m in ('sell', 'a')]


def max_input_case():
    """A repo whose code does not fit: (the prompt stays under the limit and near it, the deciding method is excerpted before
    a longer field-by-field copy, the pieces cover the prompt without a gap, the risks page names what was not read, a
    limit with room for everything cuts nothing and says nothing)."""
    copy = '\n'.join(f't.setA{i}(s.getA{i}());' for i in range(1200))
    act = ' '.join(f'repo{i}.save(t);' for i in range(12))
    repos = ''.join(f'interface R{i} extends org.springframework.data.jpa.repository.JpaRepository<Bill, Long> {{}}\n' for i in range(12))
    fields = ''.join(f'R{i} repo{i}; ' for i in range(12))
    src = f"""package com.acme.depot;
import org.springframework.web.bind.annotation.*;
import org.springframework.stereotype.Service;
@jakarta.persistence.Entity class Bill {{ Long id; }}
{repos}
@RestController class BillController {{ BillService service; @PostMapping("/bills") void add(Bill s) {{ service.copyAll(s, s); service.settle(s); }} }}
@Service class BillService {{ {fields}
void copyAll(Bill s, Bill t) {{ {copy} }}
void settle(Bill t) {{ /* {'why ' * 5000} */
{act} for (int i = 0; i < 9; i++) {{ if (i > 3) {{ repo1.delete(t); }} }} }} }}
"""
    env = {k: v for k, v in __import__('os').environ.items() if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN')}
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / 'repo/my app').mkdir(parents=True)  # a space in the path: the risks page finds what was read by file and lines
        (t / 'repo/my app/Bill.java').write_text(src, 'utf-8')
        subprocess.run([sys.executable, STACK / 'extract.py', t / 'repo', '-o', t / 'graph.json'], check=True, capture_output=True)

        def ask(limit):
            r = subprocess.run([sys.executable, CORE / 'ask.py', t / 'graph.json', '--repo', t / 'repo', '--max-input', str(limit)],
                               env=env, capture_output=True, text=True)
            return r.stdout + r.stderr, (t / 'prompt.md').read_text('utf-8')

        def risks():
            subprocess.run([sys.executable, CORE / 'docs.py', t / 'graph.json', '--answer', t / 'answer.md', '-o', t / 'docs'], check=True, capture_output=True)
            return (t / 'docs/4-risks.md').read_text('utf-8')
        (t / 'answer.md').write_text(ANSWER, 'utf-8')
        out, full = ask(100000)
        whole = risks()
        limit = len(full) // 4 - 3000  # either long method fits, not both
        cut, prompt = ask(limit)
        pieces = [(int(a), int(b)) for a, b in re.findall(r'offset (\d+) limit (\d+)', out)]
        ends = [a + b for a, b in pieces]
        return (limit - 12000 < len(prompt) // 4 <= limit and 'cut to fit' in cut, '#settle(' in prompt and '### com.acme.depot.BillService#copyAll(' not in prompt,
                len(pieces) > 1 and pieces[0][0] == 1 and ends[:-1] == [a for a, _ in pieces[1:]] and ends[-1] == len(full.splitlines()) + 1,
                'without reading all the code: 1 of the 2 longer methods' in (r := risks()) and '`BillService.copyAll`' in r,
                'cut to fit' not in out and '#copyAll(' in full and 'without reading' not in whole)


def cite_cases(graph):
    """cite.Index on the multi-repo mock graph: names that exist must not be flagged, invented ones must."""
    sys.path.insert(0, str(CORE))
    import cite
    idx = cite.Index(graph)
    idx.packages.add(next(iter(idx.packages)) + '.Admin')  # a package folder with a capitalised name
    real = ['Admin', 'SpringApplication.run', '.../shop/domain/Order.java', 'GET', 'ORDERS_PAID', 'POST /api/orders',
            'ReceiptService.kt', 'Order.java', 'notifier/receipt/Receipt', '/api/orders/**']
    fake = ['NO_SUCH_CONSTANT', '.../shop/domain/Invoice.java', 'NoSuchReceipt.kt', 'OrderServiceImpl.refundEverything',
            '/api/refunds/**', '/no-such-page.html']
    flagged = lambda tok: (idx.check(tok) or (None, True))[1] is False
    return [t for t in real if flagged(t)], [t for t in fake if not flagged(t)]


def flow_diagram_case(graph):
    """docs.flows_with_diagrams on a flow whose trigger is an endpoint: a mermaid block with the classes and writes."""
    sys.path.insert(0, str(CORE))
    import docs
    from report import Graph
    if not hasattr(docs, 'flows_with_diagrams'):
        return ''
    return docs.flows_with_diagrams(Graph(graph, include_tests=False), '## Placing an order\nTrigger: `POST /api/orders` -> `OrderController.create`.\n1. step')


def multi_overview():
    """The two-repo mock's overview, built from the hand-written answer."""
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'graph.json').write_text(json.dumps(mg), 'utf-8')
        (Path(tmp) / 'answer.md').write_text(ANSWER, 'utf-8')
        subprocess.run([sys.executable, str(CORE / 'docs.py'), 'graph.json', '--answer', 'answer.md', '-o', 'docs'],
                       check=True, capture_output=True, cwd=tmp)
        return (Path(tmp) / 'docs' / '0-overview.md').read_text('utf-8')


def partial_case():
    """docs.py on an answer without overview.users, then on one in the old page format: (numbering closes up,
    the warning names the missing field, the old format is reported)."""
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'graph.json').write_text(json.dumps(mg), 'utf-8')

        def run(text):
            (Path(tmp) / 'answer.md').write_text(text, 'utf-8')
            return subprocess.run([sys.executable, str(CORE / 'docs.py'), 'graph.json', '--answer', 'answer.md', '-o', 'docs'],
                                  capture_output=True, text=True, cwd=tmp)
        part = run(re.sub(r'=== overview.users ===\n[^=]*', '', ANSWER))
        page = (Path(tmp) / 'docs' / '0-overview.md').read_text('utf-8')
        old = run('=== README.md ===\nold page\n')
        bare = run(ANSWER.replace('`', ''))  # names without backticks cannot be checked: say so
        return ('## 2. How it works' in page and 'Who uses it' not in page, 'no overview.users' in part.stdout,
                'unknown field README.md' in old.stdout, 'cites no code names in backticks' in bare.stdout
                and 'cites no code names' not in part.stdout)


def area_case(page='2-data-model.md'):
    """A repo with two business areas, a many-to-many link table and an address embedded in two tables: the data-model
    page built from it, with no answer."""
    files = {
        'shop/sales/Invoice.java': 'package com.acme.shop.sales;\nimport jakarta.persistence.*;\nimport java.util.Set;\n'
            'import com.acme.shop.common.Address;\nimport com.acme.shop.people.Person;\nimport com.acme.shop.people.Team;\n'
            '@Entity @Table(name = "INVOICE")\npublic class Invoice {\n  @Id Long id;\n  @Embedded Address billTo;\n'
            '  @ManyToOne Person buyer;\n  @Transient Team shownTeam;\n  private transient Team cachedTeam;\n  Team gotTeam;\n  @Transient public Team getGotTeam() { return gotTeam; }\n  @OneToMany(mappedBy = "invoice") Set<InvoiceLine> lines;\n}\n',
        'shop/sales/InvoiceLine.java': 'package com.acme.shop.sales;\nimport jakarta.persistence.*;\n'
            '@Entity @Table(name = "INVOICE_LINE")\npublic class InvoiceLine {\n  @Id Long id;\n  @ManyToOne Invoice invoice;\n}\n',
        'shop/people/Person.java': 'package com.acme.shop.people;\nimport jakarta.persistence.*;\nimport java.util.Set;\n'
            'import com.acme.shop.common.Address;\n@Entity @Table(name = "PERSON")\npublic class Person {\n  @Id Long id;\n'
            '  @Embedded Address home;\n  @ManyToMany @JoinTable(name = "PERSON_TEAM") Set<Team> teams;\n}\n',
        'shop/people/Team.java': 'package com.acme.shop.people;\nimport jakarta.persistence.*;\n'
            '@Entity @Table(name = "TEAM")\npublic class Team {\n  @Id Long id;\n}\n',
        'shop/common/Address.java': 'package com.acme.shop.common;\nimport jakarta.persistence.*;\n'
            '@Embeddable\npublic class Address {\n  String street;\n}\n',
        'shop/sales/Mailer.java': 'package com.acme.shop.sales;\nimport org.springframework.core.env.Environment;\n'
            'import org.springframework.web.client.RestTemplate;\nimport org.springframework.stereotype.Service;\n'
            '@Service\npublic class Mailer {\n  private final Environment env;\n  private final RestTemplate http;\n'
            '  public Mailer(Environment env, RestTemplate http) { this.env = env; this.http = http; }\n'
            '  public void send() { http.postForObject(env.getProperty("mail.url"), "hi", String.class); }\n}\n'}
    with tempfile.TemporaryDirectory() as tmp:
        for f, text in files.items():
            (Path(tmp) / 'repo' / 'src' / 'main' / 'java' / 'com' / 'acme' / f).parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / 'repo' / 'src' / 'main' / 'java' / 'com' / 'acme' / f).write_text(text, 'utf-8')
        (Path(tmp) / 'repo' / 'pom.xml').write_text('<project><artifactId>repo</artifactId></project>', 'utf-8')
        for f, text in {'src/test/resources/application.properties': 'mail.url=x\n',
                        'src/main/resources/application.properties': 'mail.url=x\nmail.from=y\nport=1\n'}.items():
            (Path(tmp) / 'repo' / f).parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / 'repo' / f).write_text(text, 'utf-8')
        subprocess.run([sys.executable, str(STACK / 'extract.py'), str(Path(tmp) / 'repo'), '-o', str(Path(tmp) / 'graph.json')],
                       check=True, capture_output=True)
        subprocess.run([sys.executable, str(CORE / 'docs.py'), str(Path(tmp) / 'graph.json'), '-o', str(Path(tmp) / 'docs')],
                       check=True, capture_output=True)
        return (Path(tmp) / 'docs' / page).read_text('utf-8')


def no_history_risks():
    """The risks page of the mock with its git history taken out."""
    with tempfile.TemporaryDirectory() as tmp:
        bare = json.loads(json.dumps(g))
        for src in [bare.get('source', {})] + [r['source'] for r in bare.get('repos') or []]:
            src.pop('hotspots', None)
        (Path(tmp) / 'graph.json').write_text(json.dumps(bare), 'utf-8')
        subprocess.run([sys.executable, str(CORE / 'docs.py'), 'graph.json', '-o', 'docs'], check=True, capture_output=True, cwd=tmp)
        return (Path(tmp) / 'docs' / '4-risks.md').read_text('utf-8')


def where_case():
    return getattr(docs_py, 'where_table', lambda *a: [])(['`A.b`: is odd.', '`C` / `D`: two of one name.'], ('Where', "What's odd"))


def linked_case(by_id=False):
    """A repo whose entities all sit in one package (code laid out by layer): two groups of entities that point within
    themselves (16 together: over the size kept as one group), one link between the groups, two entities linked to nothing. The expected groups are what networkx's
    Louvain finds on these links, on every seed. The data-model page built from it."""
    links = {'Order': ['Member'], 'OrderLine': ['Order'], 'Payment': ['Order'], 'Refund': ['Payment', 'Order'], 'Shipment': ['Order'],
             'Parcel': ['Shipment', 'Order'], 'Invoice': ['Order'], 'Coupon': ['Order'], 'Member': ['Role', 'Permission'], 'Role': ['Permission'],
             'Permission': [], 'Session': ['Member'], 'Device': ['Member'], 'Preference': ['Member'], 'Address': ['Member'], 'Badge': ['Member'],
             'AuditEntry': [], 'Setting': []}
    with tempfile.TemporaryDirectory() as tmp:
        for name, to in links.items():
            f = Path(tmp) / 'repo' / 'src' / 'main' / 'java' / 'com' / 'acme' / 'entity' / f'{name}.java'
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(f'package com.acme.entity;\nimport jakarta.persistence.*;\n@Entity @Table(name = "{name.lower()}")\n'
                         f'public class {name} {{\n  @Id Long id;\n' + ''.join(f'  Long {b[0].lower() + b[1:]}Id;\n' if by_id else f'  @ManyToOne {b} {b.lower()};\n' for b in to) + '}\n', 'utf-8')
        (Path(tmp) / 'repo' / 'pom.xml').write_text('<project><artifactId>repo</artifactId></project>', 'utf-8')
        subprocess.run([sys.executable, str(STACK / 'extract.py'), str(Path(tmp) / 'repo'), '-o', str(Path(tmp) / 'graph.json')],
                       check=True, capture_output=True)
        subprocess.run([sys.executable, str(CORE / 'docs.py'), str(Path(tmp) / 'graph.json'), '-o', str(Path(tmp) / 'docs')],
                       check=True, capture_output=True)
        page = (Path(tmp) / 'docs' / '2-data-model.md').read_text('utf-8')
    return [ln for ln in page.splitlines() if re.match('##+ ', ln) or ln.startswith('Jump to:')], page


def id_ents(tables):
    """Hand-made entities of one package: name -> its fields, all plain Longs."""
    return [{'id': 'p.' + n, 'name': n, 'table': n.upper(), 'package': 'p', 'fields': {
        f: {'type_raw': 'Long', 'static': False, 'annotations': []} for f in fs.split()}} for n, fs in tables.items()]


def id_page(tables, *story):
    return '\n'.join(docs_py.data_model_md(id_ents(tables), [], {}, lambda t: '', None, {}, story))


CHAIN = {'Customer': '', 'Order': 'customerId', 'Payment': 'orderId', 'Product': '', 'Carrier': 'productId', 'Depot': 'carrierId'} | {
    n: 'depotId' for n in ('Red', 'Blue', 'Green', 'Pink', 'Grey', 'Gold', 'Teal', 'Lime')}
HEADS = {'Customer': '', 'Order': 'customerId'} | {h: 'orderId' for h in ('Payment', 'Shipment', 'Invoice')} | {
    k: h + 'Id' for h, ks in {'payment': 'Card Refund Payout Dispute', 'shipment': 'Parcel Label Pallet Route',
                              'invoice': 'Reminder Credit Dunning Stamp'}.items() for k in ks.split()}


def hub_case():
    """Six entities in one package, in four groups: S is pointed to from three of them."""
    try:
        return diagrams_py.hubs([{'name': n, 'package': 'p', 'table': n} for n in 'SABCDE'],
                                [('A', 'S', False, None), ('C', 'S', False, None), ('E', 'S', False, None), ('A', 'B', False, None)],
                                {'S': 's', 'A': 'a', 'B': 'a', 'C': 'c', 'D': 'c', 'E': 'e'})
    except TypeError as e:  # no domain argument yet
        return str(e)


def link_case():
    """The arrows of a picture for each kind of link, and which entities are listed inside another's box."""
    def ent(name, **fields):
        return {'name': name, 'table': name, 'package': 'p', 'fields': {
            n: {'type_raw': t, 'static': False, 'annotations': [{'name': a, 'args': {}}] if a else []} for n, (t, a) in fields.items()}}
    ents = [ent('Order', customerId=('Long', None), lines=('Set<OrderLine>', 'OneToMany'), receipt=('Receipt', 'OneToOne'), parent=('Order', 'ManyToOne')),
            ent('OrderLine', order=('Order', 'ManyToOne')), ent('Receipt'), ent('Customer', role=('Role', 'ManyToOne'), tags=('Set<Tag>', 'ManyToMany')),
            ent('Role'), ent('Tag'), ent('User', role=('Role', 'ManyToOne'))]
    if not hasattr(diagrams_py, 'links'):
        return None
    link = diagrams_py.links(ents, diagrams_py.relations(ents), [], {'OneToOne': 'one', 'ManyToMany': 'many'})
    return sorted(link), diagrams_py.parts(link, ents), diagrams_py.self_links(ents)


def table_fields_case():
    """What the prompt says a table holds: its own fields by name, links with their target; most linked first when cut."""
    import report
    f = lambda **k: {n: {'type_raw': t, 'static': False} for n, t in k.items()}
    ents = [{'id': 'p.' + n, 'name': n, 'table': n, 'fields': x} for n, x in (
        ('Alone', f(note='String')), ('Bill', f(lines='Set<Line>', payer='Person')), ('Line', f(sku='String')), ('Person', f(name='String')))]
    fields = getattr(report, 'table_fields', lambda *a: None)
    return fields(ents, 1000), fields(ents, 40)


def story_case():
    """Fourteen linked entities: the opening picture holds the ones the story names (a small table through its owner, a hub
    or unknown name skipped), else the seven most linked."""
    near = {n: {'A'} for n in 'ABCDEFGHI'}
    return getattr(docs_py, 'story_entities', lambda *a: None)(['`B` then `Part`.', '`Hub`, `Nope`, `C.save` and `A`; `B` again.'], {'Part': 'D'}, near | {'Part': {'D'}})


def id_link_case():
    """Links kept only as id fields: class suffix, table prefix and short form, snake case, a role before the name; an id of
    another system, a name two entities share and a word ending in id are no links."""
    ent = lambda n, tb, *fs: {'name': n, 'table': tb, 'package': 'p', 'fields': {f: {'type_raw': 'Long', 'static': False} for f in fs}}
    ents = [ent('AccountEntity', 'T_ACCT', 'accountId'), ent('TradeEntity', 'T_TRADE', 'fromAccountId', 'toAccountId', 'paid', 'externalTradeId'),
            ent('TradeLegEntity', 'T_TRADE_LEG', 'trade_id', 'externalAccountId'), ent('FeeEntity', 'T_FEE', 'acctId', 'tradeLegID')]
    return sorted(getattr(diagrams_py, 'id_links', lambda *a: [])(ents)), getattr(diagrams_py, 'id_links', lambda *a: [])(
        [ent('A', 'X_ITEM'), ent('Item', 'Y'), ent('X', 'ITEM'), ent('B', 'B', 'itemId')])


def stack_case():
    from report import Graph
    G = Graph(g, include_tests=False)
    ids = {G.tname(t): t for t in G.types}
    return getattr(docs_py, 'layer_stack', lambda *a: ([], []))(G, [ids['OrderController'], ids['OrderServiceImpl'], ids['OrderRepository']],
        [('Mappers', 'convert.'), ('Order services', 'logic.'), ('Entities', 'rows.'), ('Repositories', 'data.'), ('Controllers', '')])


def flows_contents_case():
    return getattr(docs_py, 'flows_contents', lambda t: [])('## Placing an order\nTrigger: `POST /api/orders` -> `OrderController.create`\n1. step\n\n'
                               '## Two triggers\nTrigger: `POST /a` -> `A.a`; `PUT /b` -> `B.b`\n\n## No trigger\n1. step')


def stale_left():
    """Run docs.py into a folder holding a page it wrote under an older numbering; True if that page is still there."""
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'graph.json').write_text(json.dumps(mg), 'utf-8')  # the checks run after the main temp folder is gone
        run = lambda: subprocess.run([sys.executable, '-I', str(CORE / 'docs.py'), 'graph.json', '-o', 'docs'],  # relative, as people type it
                                     check=True, capture_output=True, text=True, cwd=tmp)
        run()
        (Path(tmp) / 'docs' / '1-architecture.md').rename(Path(tmp) / 'docs' / '9-old-page.md')  # a real page, old number
        run()
        return (Path(tmp) / 'docs' / '9-old-page.md').exists()


def own_files_kept():
    """Run docs.py into a folder that holds someone's own pages: which survive intact, and does a run that would
    overwrite one stop with an ERROR instead (exit codes of both runs, the ERROR, the page intact)."""
    with tempfile.TemporaryDirectory() as tmp:
        d, own = Path(tmp) / 'docs', {'README.md': '# My project\nmine\n', 'api.md': '# API\nmine\n', '1-setup.md': '# Setup\nmine\n'}
        d.mkdir()
        for name, text in own.items():
            (d / name).write_text(text, 'utf-8')
        (Path(tmp) / 'graph.json').write_text(json.dumps(mg), 'utf-8')
        run = lambda: subprocess.run([sys.executable, '-I', str(CORE / 'docs.py'), 'graph.json', '-o', 'docs'],
                                     capture_output=True, text=True, cwd=tmp)
        first = run()
        kept = sorted(n for n, t in own.items() if (d / n).exists() and (d / n).read_text('utf-8') == t)
        (d / '0-overview.md').write_text('# Start here\nmine\n', 'utf-8')  # a page of theirs with a name docs.py writes
        second = run()
        return (kept, first.returncode, second.returncode, 'ERROR' in second.stdout + second.stderr,
                (d / '0-overview.md').read_text('utf-8') == '# Start here\nmine\n')


def citations_place(answer_text):
    """The skill's layout: docs straight in the output folder, working files in .work/ under it. Where citations.md goes."""
    with tempfile.TemporaryDirectory() as tmp:
        out, work = Path(tmp) / 'out', Path(tmp) / 'out' / '.work'
        work.mkdir(parents=True)
        (work / 'graph.json').write_text(json.dumps(mg), 'utf-8')
        (work / 'answer.md').write_text(answer_text, 'utf-8')
        subprocess.run([sys.executable, '-I', str(CORE / 'docs.py'), work / 'graph.json', '--answer', work / 'answer.md', '-o', out],
                       check=True, capture_output=True, text=True)
        return sorted(p.relative_to(tmp).as_posix() for p in Path(tmp).rglob('citations.md'))


def cascade_case():
    """cascaded() on a hand-built entity graph: P has relations with each cascade kind, A cascades on to B."""
    sys.path.insert(0, str(CORE))
    import docs
    if not hasattr(docs, 'cascaded'):
        return None
    rel = lambda t, kind, casc=None: {'type_raw': t, 'annotations': [{'name': kind, 'args': {'cascade': casc} if casc else {}}]}
    fields = {'P': {'a': rel('Set<A>', 'OneToMany', 'CascadeType.ALL'), 'r': rel('List<R>', 'OneToMany', 'CascadeType.REMOVE'),
                    'm': rel('Set<M>', 'ManyToMany', '{CascadeType.PERSIST}'), 'n': rel('N', 'ManyToOne'),
                    'f': rel('F', 'ManyToOne', '{CascadeType.REFRESH}')},
              'A': {'b': rel('Set<B>', 'OneToMany', 'CascadeType.ALL')}}
    G = type('G', (), {})()
    G.nodes = {x: {'name': x, 'role': 'entity', 'fields': fields.get(x, {})} for x in 'PARMNFB'}
    from report import stack_rules
    G.rules = stack_rules('spring')
    return docs.cascaded(G, 'P', False), docs.cascaded(G, 'P', True)


def databases_case():
    """databases() on a hand-made repo: URLs, escaped colons, driver classes, comments and placeholders."""
    sys.path.insert(0, str(ROOT / 'codebase_docs' / 'spring'))
    import extract
    if not hasattr(extract, 'databases'):
        return None
    files = {'src/main/resources/application.yml': 'spring:\n  datasource:\n    url: jdbc:postgresql://db/shop\n',
             'src/main/resources/profiles/dev/db.properties': 'db.url=${DB_URL}\ndb.driver=com.mysql.cj.jdbc.Driver\n',
             'src/main/resources/application-docker.properties': '#db.url=jdbc:oracle:thin:@x\ndb.url=jdbc\\:h2\\:mem\\:t\n',
             'src/test/resources/test.properties': 'db.url=jdbc:h2:mem:t;USER=secret-user\n',
             'src/main/resources/mongo.yml': 'uri: mongodb+srv://u:p@cluster/x\n'}
    with tempfile.TemporaryDirectory() as tmp:
        for f, text in files.items():
            (Path(tmp) / f).parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / f).write_text(text, 'utf-8')
        return sorted((d['name'], d['where']) for d in extract.databases(Path(tmp))), json.dumps(extract.databases(Path(tmp)))


def switch_graph():
    """The deployment-switch mock (a web app and Lambda functions, one switch) extracted to a graph."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(ROOT / 'codebase_docs' / 'spring' / 'extract.py'), str(HERE / 'mock-switch'),
                        '-o', str(Path(tmp) / 'graph.json')], check=True, capture_output=True)
        return json.loads((Path(tmp) / 'graph.json').read_text('utf-8'))


def flow_layout_case():
    """flows_md on one flow, and what the freeze flow of the switch mock uses outside the project."""
    sys.path.insert(0, str(CORE))
    import docs
    from report import Graph
    text = docs.flows_md([{'name': 'Freeze', 'Trigger': 'x', 'Steps': '1. a\n2. b', 'Reads': 'R', 'Writes': 'W'}])
    G = Graph(switch_graph(), include_tests=False)
    start = next(m for m in G.methods if m.endswith('AdminController#freeze(String)'))
    return text, docs.reach(G, start)[2]


def core_stack_words():
    """String literals in core/*.py (docstrings and comments aside) that name Spring things: these belong in spring/rules.py."""
    import ast
    words = re.compile(r'Spring|JPA|JPQL|DynamoDB|Java\b|Kotlin|@Table|ModelAttribute|Conditional|Transactional|```java')
    hits = []
    for f in sorted(CORE.glob('*.py')):
        tree = ast.parse(f.read_text('utf-8'))
        docs = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef))
                and n.body and isinstance(n.body[0], ast.Expr)}
        hits += [f'{f.name}:{n.lineno}' for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
                 and id(n) not in docs and words.search(n.value)]
    return hits


entries = {n['id'].split('.')[-1]: n['entry'] for n in g['nodes'] if n.get('entry')}
dbs = databases_case()
flow_text, flow_uses = flow_layout_case()
sw_graph = switch_graph()


def switch_pages():
    """The switch mock's overview and digest, built with no answer."""
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'graph.json').write_text(json.dumps(sw_graph), 'utf-8')
        subprocess.run([sys.executable, str(CORE / 'docs.py'), 'graph.json', '-o', 'docs'], check=True, capture_output=True, cwd=tmp)
        subprocess.run([sys.executable, str(CORE / 'report.py'), 'graph.json', '-o', 'digest.md'], check=True, capture_output=True, cwd=tmp)
        return (Path(tmp) / 'docs' / '0-overview.md').read_text('utf-8'), (Path(tmp) / 'digest.md').read_text('utf-8')


def lookup_case():
    """lookup.py in the skill layout (<out>/.work/graph.json, pages in <out>): what a follow-up question names."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / 'codebase-docs'
        subprocess.run([sys.executable, str(STACK / 'extract.py'), str(MOCK), '-o', str(out / '.work' / 'graph.json')],
                       check=True, capture_output=True)
        subprocess.run([sys.executable, str(CORE / 'docs.py'), str(out / '.work' / 'graph.json'), '-o', str(out)],
                       check=True, capture_output=True)
        run = lambda q: subprocess.run([sys.executable, str(CORE / 'lookup.py'), str(out / '.work' / 'graph.json'), q],
                                       capture_output=True, text=True)
        return run('when an order is cancelled, how is the customer told by sms? zebra'), run('how does it work?')


def hook_case():
    """lookup.py --hook as Claude Code runs it: the prompt event on stdin, docs in <repo>/codebase-docs/."""
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / 'shop'
        shutil.copytree(MOCK, repo)
        subprocess.run([sys.executable, str(STACK / 'extract.py'), str(repo), '-o', str(repo / 'codebase-docs' / '.work' / 'graph.json')],
                       check=True, capture_output=True)
        subprocess.run([sys.executable, str(CORE / 'docs.py'), str(repo / 'codebase-docs' / '.work' / 'graph.json'), '-o',
                        str(repo / 'codebase-docs')], check=True, capture_output=True)
        env = {k: v for k, v in __import__('os').environ.items() if k != 'CODEBASE_DOCS_LOOKUP'}
        out, codes = {}, set()
        for key, stdin, extra in [('question', json.dumps({'prompt': 'What happens when an order is cancelled?', 'cwd': str(repo / 'src')}), {}),
                                  ('ask', json.dumps({'prompt': '/codebase-docs:ask order cancelled', 'cwd': str(repo)}), {}),
                                  ('statement', json.dumps({'prompt': 'rename the cancel method', 'cwd': str(repo)}), {}),
                                  ('command', json.dumps({'prompt': '/review what about cancel?', 'cwd': str(repo)}), {}),
                                  ('bad', '{not json', {}),
                                  ('off', json.dumps({'prompt': 'What happens when an order is cancelled?', 'cwd': str(repo)}),
                                   {'CODEBASE_DOCS_LOOKUP': 'off'})]:
            r = subprocess.run([sys.executable, '-I', str(CORE / 'lookup.py'), '--hook'], input=stdin, capture_output=True,
                               text=True, env=env | extra)
            out[key], codes = r.stdout, codes | {r.returncode}
        return out | {'codes': codes}


sw_page, sw_digest = switch_pages()
lk, lk_empty = lookup_case()
hk = hook_case()
sys.path.insert(0, str(CORE))
import lookup as lookup_py  # noqa: E402
with tempfile.TemporaryDirectory() as tmp:  # a page in plain words, the class cited on the line below it
    (Path(tmp) / '3-flows.md').write_text('## When a shopper buys\nTrigger: `Checkout.run`.\n\n\n'
                                          'Refunds are not covered here.\n\n\n\n`Unrelated` is cited far from both words.\n', 'utf-8')
    found = lookup_py.doc_words({Path(tmp) / '3-flows.md': (Path(tmp) / '3-flows.md').read_text('utf-8')}, ['buy', 'refund'],
                                {'t.Checkout': {'name': 'Checkout'}, 't.Unrelated': {'name': 'Unrelated'}})
    lk_docs = {q: {t for t, ws in found.items() if q in ws} for q in ['buy', 'refund']}
SECTION_PAGES = {  # a flow in plain words with a diagram, a route list, and a section on something else
    Path('3-flows.md'): '# Key flows\n## Customer registration\nTrigger: `AuthApi.register`\n```mermaid\nflowchart LR\n  A --> B\n```\n'
                        '1. `CustomerFacade.register` saves the new customer.\n## Change order status\n1. `OrderApi.status` sets it.\n',
    Path('5-api.md'): '# API\n## Customer registration\n- POST /customer/register\n'}
lk_sections = lookup_py.doc_sections(SECTION_PAGES, lookup_py.question_words('How does a new customer register?'), 2000)
EXCERPT_SRC = ''.join(f'    step({i});\n' for i in range(1, 61))
with tempfile.TemporaryDirectory() as tmp:  # a 62-line method: the excerpt holds all of it, not its first 40 lines
    (Path(tmp) / 'Big.java').write_text('void run() {\n' + EXCERPT_SRC + '}\n', 'utf-8')
    fake = SimpleNamespace(methods={'m': {'type': 't', 'line': 1, 'end_line': 62}}, types={'t': {'file': 'Big.java'}},
                                 is_setter=lambda m: False)
    lk_excerpt = lookup_py.excerpts(fake, ['m'], tmp, 2000)
LONG_HOOK = ''.join(f'line {i} of a long lookup |\n' for i in range(900))  # about 24,000 characters
lk_types = re.findall(r'^## (\S+)', lk.stdout, re.M)
sw = (sw_graph.get('switches') or [{}])[0]
words_line = next((l for l in md.splitlines() if l.startswith('Words used across names')), '')
hidden = hidden_logic_case()
XML_MAPPER = {'com/acme/depot/BoxMapper.java': 'package com.acme.depot;\nimport org.apache.ibatis.annotations.Mapper;\n@Mapper public interface BoxMapper { String find(long id); }\n'}
LOOPED_GETTERS = {'com/acme/depot/Gate.java': """package com.acme.depot;
class Gate {
  org.springframework.jdbc.core.JdbcTemplate jdbc;
  String getCode() { getKey(); return find(); }
  String getKey() { return getCode(); }
  String getLeft() { return getRight(); }
  String getRight() { return getLeft(); }
  String find() { return jdbc.queryForObject("SELECT code FROM gates", String.class); }
}
"""}
FAKED_REPOSITORY = {'com/acme/depot/Bills.java': """package com.acme.depot;
import org.springframework.web.bind.annotation.*;
@jakarta.persistence.Entity class Bill { Long id; }
interface BillRepository extends org.springframework.data.jpa.repository.JpaRepository<Bill, Long> { java.util.List<Bill> getLate(); }
@RestController class BillController { BillRepository bills; @GetMapping("/late") Object late() { return bills.getLate(); } }
""", '../../test/java/com/acme/depot/FakeBills.java': """package com.acme.depot;
class FakeBills implements BillRepository { public java.util.List<Bill> getLate() { return null; } }
"""}
JOINED_NAMES = {'com/acme/depot/CrateDao.java': """package com.acme.depot;
import org.springframework.data.jpa.repository.Query;
interface CrateNames {
  String CRATES = "crates";
  String DELETE_OLD = "DELETE FROM old_";
  String RENAME = "update Crate c set c.name = ?1";
}
interface CrateRepository {
  @Query(value = "select * from big_" + CrateNames.CRATES, nativeQuery = true) Object inAnnotation();
  @Query("update Crate c " + "set c.open = c.open + 1") void split();
  @Query(CrateNames.RENAME) void byConstant();
}
class CrateDao {
  org.springframework.jdbc.core.JdbcTemplate jdbc;
  void prefix() { jdbc.update("DELETE FROM app_" + CrateNames.CRATES); }
  void schema() { jdbc.update("DELETE FROM app." + CrateNames.CRATES); }
  void constantPrefix() { jdbc.update(CrateNames.DELETE_OLD + CrateNames.CRATES); }
  void choice(boolean all) { jdbc.update("DELETE FROM lids" + (all ? "" : pick("SELECT id FROM hinges"))); }
  String pick(String s) { return s; }
}
""", 'com/acme/depot/LidStore.kt': """package com.acme.depot
private const val LIDS = "lids"
interface LidStore {
    @org.springframework.data.jpa.repository.Query("select * from kt_$LIDS")
    fun inTemplate(): Any
}
"""}
two_receivers = hidden_logic_case(TWO_RECEIVERS)[1]
checks = {
    'extract: a table name joined from parts is one table, in code, annotations and Kotlin templates; the parts are none':
        hidden_logic_case(JOINED_NAMES)[0] == {
            'inAnnotation': ['big_crates'], 'split': ['Crate'], 'byConstant': ['Crate'], 'prefix': ['app_crates'], 'schema': ['app.crates'],
            'constantPrefix': ['old_crates'], 'choice': ['hinges', 'lids'], 'inTemplate': ['kt_lids']},
    'report: a fake of a repository in the tests does not hide its getter from the flow':
        '- BillRepository.getLate' in hidden_logic_case(FAKED_REPOSITORY)[1].split('### GET /late')[-1].split('##')[0],
    'report: getters that call each other do work when one of them reads the database, whichever is judged first':
        hidden_logic_case(LOOPED_GETTERS)[2] == {'getCode', 'getKey', 'find'},
    'report: a method called twice by one method, through two services, has one caller there and one line in the flow, '
    'where it is called first':
        'Dock.open: 2 callers' in two_receivers
        and re.findall(r'^- (\S+)', two_receivers.split('### POST /open')[1].split('##')[0], re.M) == ['Dock.open', 'YardController.ring'],
    'extract: SQL is found through constants (nested class, static import, enum, joined table name, Kotlin top level and companion); '
    'a WITH name, a shadowing parameter and a log text are no tables':
        hidden[0] == {'getHeavy': ['heavy_pallets'], 'getOne': ['pallets'], 'setMoved': ['moves'], 'trucks': ['trucks'],
                      'recent': ['arrivals'], 'getDrivers': ['drivers'], 'routes': ['routes']},
    'extract: one method saving through two services with a shared base class writes both tables': shared_base_case()[0] == ['Bill', 'Stock'],
    'docs: a table written at the end of a long call chain is still listed': shared_base_case()[1] == ['Bill'],
    'ask: --max-input cuts only what does not fit, keeps the method that decides over a longer copy, and the risks page says what was not read':
        max_input_case() == (True,) * 5,
    'report: a getter that reads the database is a step of the flow':
        'JdbcPalletDao.getHeavy' in hidden[1].split('GET /heavy', 1)[-1][:400] and 'SQL SELECT heavy_pallets' in hidden[1],
    'ask: methods named like accessors are excerpted when they do work, by what they do and not by their line count':
        {'getHeavy', 'getOne', 'setMoved', 'getSummary', 'getDrivers'} <= hidden[2] and not {'getLabel', 'getCopy'} & hidden[2],
    'report: a getter that does work and has no caller is not called unused: frameworks call getters by reflection':
        'getSummary' not in hidden[1].split('nused', 1)[-1] and 'explain' in hidden[1].split('nused', 1)[-1],
    'extract: data access classes with no table found are a loud warning, and only then':
        'WARNING: no table found for 1 of 1 data access classes' in hidden_logic_case(XML_MAPPER)[3] and 'no table found' not in hidden[3],
    'lookup: a follow-up question finds its classes, with doc pages, line ranges, callers and calls':
        lk.returncode == 0 and lk_types[:1] == ['SmsNotificationService']
        and re.search(r'^## SmsNotificationService .*\n.*\ndocs: [^\n]*6-integrations\.md:\d+', lk.stdout, re.M) is not None
        and '- orderCancelled(Order) L19-20\n  calls: SmsNotificationService.SmsGateway.text' in lk.stdout
        and 'called by: OrderController.cancel' in lk.stdout,
    'lookup: words no name holds are named, and a prefix only matches with a word ending (customer is not Custom)':
        "'zebra'" in lk.stdout and 'WARNING' in lk.stdout and re.search(r'^## OrderItemRepositoryCustom .*\nmatched: [^\n]*customer', lk.stdout, re.M) is None
        and 'OrderItemRepositoryCustom' in lk.stdout
        and lookup_py.hits(['customer'], {'custom'}) == set() and lookup_py.hits(['cancelled', 'pay'], {'cancel', 'payment'}) == {'cancelled', 'pay'},
    'lookup: plain words reach code names through the docs pages, and a verb with its particle is tried as one word':
        lk_docs == {'buy': {'t.Checkout'}, 'refund': set()}
        and {'login', 'signup'} <= set(lookup_py.question_words('how do people log in, and who signs up?'))
        and lookup_py.question_words('how does it work?') == [],
    'lookup hook: a question in a repo with docs gets the lookup and the source of the methods it names; '
    'other prompts, other commands, bad input and CODEBASE_DOCS_LOOKUP=off get nothing':
        hk['question'].startswith('[codebase-docs] Local lookup') and '## Source of the matched methods' in hk['question']
        and 'OrderServiceImpl.java:51-' in hk['question'] and 'notificationService.orderCancelled(order);' in hk['question']
        and '## OrderServiceImpl' in hk['ask'] and hk['statement'] == hk['command'] == hk['bad'] == hk['off'] == ''
        and hk['codes'] == {0},
    'lookup: the docs section a question is about comes with it, diagram left out; route and table lists do not':
        len(lk_sections) == 1 and lk_sections[0].startswith('## From the docs: 3-flows.md, Customer registration')
        and '`CustomerFacade.register`' in lk_sections[0] and 'mermaid' not in lk_sections[0] and 'Change order status' not in lk_sections[0],
    'lookup: a matched method comes whole, not cut at 40 lines':
        'Big.java:1-62' in lk_excerpt and '61     step(60);' in lk_excerpt,
    'lookup hook: output stays under the 10,000 characters Claude Code passes inline, cut at a line end and saying so':
        len(lookup_py.fit(LONG_HOOK)) <= 10000 and lookup_py.fit(LONG_HOOK).endswith('docs pages or files above for more)')
        and LONG_HOOK.startswith(lookup_py.fit(LONG_HOOK).rsplit('\n', 1)[0] + '\n')
        and lookup_py.fit('short\ntext') == 'short\ntext',
    'lookup: a question with no searchable words is an ERROR, not an empty answer':
        lk_empty.returncode == 1 and 'ERROR' in lk_empty.stderr,
    'digest: words recurring across names, for key terms, without common programming words':
        bool(re.search(r'\border \d+', words_line)) and not re.search(r'\b(service|controller|impl|repository) \d', words_line),
    'extract: a deploy-template parameter with several values is a deployment switch, with what each value adds':
        sw.get('name') == 'Audience' and sw.get('values') == ['public', 'internal']
        and sw.get('only') == {'public': [], 'internal': ['ReconcileFunction', 'ReconcileQueue']}
        and sw.get('env') == ['AUDIENCE', 'SPRING_PROFILES_ACTIVE'] and sw.get('network') == ['Network'],
    'extract: the code that follows the switch: profile classes, settings files, readers and their callers':
        sw.get('classes') == {'public': ['com.acme.accounts.partner.PartnerController'], 'internal': ['com.acme.accounts.admin.AdminController']}
        and sw.get('settings', {}).get('internal') == ['web/src/main/resources/application-internal.yml']
        and sw.get('set_by_settings') == ['com.acme.accounts.security.ApiKeyConfig', 'com.acme.accounts.security.SsoConfig',
                                          'com.acme.accounts.service.AccountService']
        and sw.get('readers') == ['com.acme.accounts.jobs.Audience'] and len(sw.get('used_by', [])) == 1,
    'extract: no network ids, only names, are kept from the template':
        'subnet-' not in json.dumps(sw_graph) and 'sg-' not in json.dumps(sw_graph),
    'docs: the overview shows the deployments side by side, one column per switch value':
        re.search(r'## \d+\. Deployments\nOne codebase, deployed once per value of `Audience` \(set in `infra/template\.yaml`\)\.\n\n'
                  r'\| \| `public` \| `internal` \|\n\|---\|---\|---\|\n\| Deployed only here \| - \| `ReconcileFunction`, `ReconcileQueue` \|',
                  sw_page) is not None
        and '| Classes active only here (profile) | `PartnerController` | `AdminController` |' in sw_page,
    'digest: the model gets the same switch facts': 'Deployment switch `Audience` (infra/template.yaml)' in sw_digest
        and 'Deployed only here: public: -, internal: ReconcileFunction, ReconcileQueue' in sw_digest,
    'docs: no Deployments section when the code has no switch': 'Deployments' not in docs['overview.md'],
    'docs: the Reads, Writes... lines of a flow stand apart from its steps, one per line':
        '2. b\n\n- **Reads:** R\n- **Writes:** W' in flow_text,
    'docs: what a flow uses outside leaves out framework plumbing (ApplicationEventPublisher)':
        'ApplicationEventPublisher' not in flow_uses,
    'extract: databases from connection strings and driver classes, by setup; comments, placeholders and secrets left out':
        dbs is not None and dbs[0] == [('H2', 'docker profile'), ('H2', 'tests'), ('MongoDB', 'src/main/resources/mongo.yml'),
                                       ('MySQL', 'dev profile'), ('PostgreSQL', 'main config')]
        and 'secret' not in dbs[1] and 'cluster' not in dbs[1],
    'digest and docs: the databases config files name': 'Databases in config (type only, from connection strings): PostgreSQL (main config)' in md,
    'POST endpoint with class prefix': entries.get('OrderController#create(CreateOrderRequest)') == {'kind': 'http', 'verb': 'POST', 'path': '/api/orders'},
    'RequestMapping(method=POST)': entries.get('PaymentWebhookController#onPaymentResult(PaymentResult)', {}).get('verb') == 'POST',
    'kafka listener': entries.get('RestockListener#onRestock(String)', {}).get('kind') == 'kafka',
    'scheduled job': entries.get('OrderExpiryJob#run()', {}).get('kind') == 'schedule',
    'servlet entry': entries.get('PriceCheckServlet#doGet(HttpServletRequest,HttpServletResponse)', {}).get('kind') == 'framework',
    'single impl shown through interface': '- OrderServiceImpl.placeOrder  @Transactional  (via OrderService)' in md,
    'multi impl lists both': 'NotificationService.orderConfirmed  (interface, 2 implementations)' in md and 'SmsNotificationService.orderConfirmed' in md,
    'nested type field via this.': 'SmsNotificationService.SmsGateway.text' in md,
    'static import call': any(e['src'].endswith('PriceCheckServlet#doGet(HttpServletRequest,HttpServletResponse)') and e['dst'].endswith('Money#round(BigDecimal)') for e in g['edges']),
    'state transition visible': 'Order.setStatus(OrderStatus.PAID)' in md,
    'repository -> table': 'OrderRepository.save [DB orders]' in md,
    'raw SQL table': 'raw SQL table `stock`' in md,
    'external HTTP': 'EXT RestTemplate.postForObject' in md,
    'kafka topic produced': '"orders.paid"' in md,
    'config key, no value': 'payment.gateway.base-url' in md and 'pay.example.test' not in md,
    'JDK calls not integrations': 'java.util' not in md.split('## Data and integrations')[1].split('##')[0],
    'dead class found': '- type LegacyDiscountCalculator' in md,
    'used classes not dead': not any(f'- type {n} ' in md for n in ('Money', 'CreateOrderRequest', 'OrderStatus')),
    'enum values': 'values: CREATED, PAID, SHIPPED, EXPIRED, CANCELLED' in md,
    'resolution >= 85%': g['meta']['call_resolution_rate'] >= 0.85,
    'logger is not an integration': 'Logger' not in md and 'EXT Logger' not in md,
    'catch var, enum constant, library chain resolved': not any(k.startswith(('e.', 'OrderStatus.', 'OrderStatus.CANCELLED')) or 'toLowerCase' in k
                                                                for k, _ in g['meta']['unresolved_top']),
    'JPQL aliases are not tables': 'findWithItems' in md and 'o.items' not in md and '[SQL SELECT Order]' in md,
    'copy-setters hidden, constant setters kept': 'setCustomerId' not in md.split('## Flows')[1].split('## Data')[0],
    'shared subtree printed once': md.count('- EXT JavaMailSender.send(msg)') == 1 and '(see above)' in md,
    'budget respected': len(small_md) // 4 <= 1500 * 1.05 and 'WARNING' in run_small.stdout,
    'ask: dry run sends nothing, prompt has digest, handler and service source': 'nothing sent' in run_ask.stdout
        and '<digest>' in prompt and 'OrderController#create' in prompt and 'OrderServiceImpl#placeOrder' in prompt
        and '=== controllers ===' in prompt and '=== overview.one_line ===' in prompt,
    'build tooling (.mvn wrapper) is not app code': not any('MavenWrapper' in n['id'] for n in g['nodes']),
    'same-arity overload picked by argument type': any(e['dst'].endswith('Money#round(BigDecimal)') and 'placeOrder' in e['src'] for e in g['edges'])
        and not any(e['dst'].endswith('Money#round(double)') and 'placeOrder' in e['src'] for e in g['edges'])
        and any(e['dst'].endswith('Money#round(double)') and 'rounding' in e['src'] for e in g['edges']),
    'log messages are not SQL': not any(n.get('sql') for n in g['nodes'] if n['id'].endswith('RestockListener#onRestock(String)'))
        and 'raw SQL table `stock`' in md,
    'docs: 7 files, answer parts merged': len(docs) == 7 and 'README-TEXT' in docs['overview.md'] and 'ARCH-TEXT' in docs['architecture.md']
        and 'FLOW-TEXT' in docs['flows.md'] and 'RISK-TEXT' in docs['risks.md'] and 'answer fields found: 21/21' in run_docs.stdout
        and 'WARNING: ' not in run_docs.stdout.replace('WARNING: not found in code', ''),
    'docs: elided paths written in full, unknown ones left as written': '`src/main/java/com/acme/shop/domain/Order.java`' in docs['overview.md']
        and '`src/.../Nope.java` (not found in code)' in docs['overview.md'],
    'docs: elided path linked when the docs sit inside the repo': path_link == '[`src/main/java/com/acme/shop/domain/Order.java`](../src/main/java/com/acme/shop/domain/Order.java)',
    'docs: build modules and dependencies on the integrations page, not the overview': '## Build' in docs['integrations.md']
        and '| `shop-orders` | 1.4.2 |' in docs['integrations.md'] and 'Main dependencies' not in docs['overview.md'] and '](6-integrations.md#build)' in docs['overview.md'],
    'docs: only the languages and entity kinds the code uses': 'source files (Java), ' in docs['overview.md']
        and '4 entities (DynamoDB and JPA):' in docs['overview.md'] and 'source files (Java and Kotlin), ' in mpages['overview.md'],
    'docs: other entry points counted by the kinds the code has': '- 6 HTTP endpoints in 3 controllers, 7 other entry points (1 framework, 1 kafka, 1 lambda, 1 main, 3 schedule): see [api](5-api.md).' in docs['overview.md'],
    'docs: the repo README is pointed to for build and run, not restated': '- How to build and run: `README.md`' in docs['overview.md']
        and '## 7. Key facts' in docs['overview.md'],
    'ask: the model is asked for content fields, never layout': 'no headings, section numbers, tables or diagrams' in prompt
        and '=== overview.uses ===' in prompt and 'Put every code name in backticks' in prompt and 'unclear from the code, ask the team' in prompt and '=== architecture.feature_map ===' in prompt and '## ' not in prompt.split('<source_excerpts>')[-1].split('</source_excerpts>')[-1],
    'docs: the script lays out the pages from the fields': re.search(r'> \*\*In one line:\*\* ONE-LINE\n\n## 1\. What it does\nREADME-TEXT.*## 2\. Who uses it\n- \*\*Shoppers:\*\* place orders.*'
        r'## 6\. How the code is organised\n\| Module \| Holds \|\n\|---\|---\|\n\| `shop-orders` \| the order service \|.*## 7\. Key facts\n.*\*\*Next:\*\* \[architecture\]\(1-architecture\.md\)',
        docs['overview.md'], re.S) is not None
        and '## Where each feature lives\n| Feature | API | Logic |\n|---|---|---|\n| Orders | `OrderController` | `OrderServiceImpl` |' in docs['architecture.md']
        and re.search(r'\*\*Summary\.\*\* ARCH-TEXT\n\n## How a request moves through the code\n.*```\n\n\*\*One real request: what each layer hands the next\*\* .*'
                      r'## Each layer in detail\n.*## Shared concerns\n.*## Where each feature lives\n.*'
                      r'## Files to open first\nOpen these .*\n\n1\. \*\*`Order\.java`\*\*: the central entity', docs['architecture.md'], re.S) is not None
        and not (Path(d) / 'docs' / 'reference' / 'architecture.md').exists()
        and '## Where the code breaks its own pattern' not in docs['architecture.md']
        and 'Files to open first' not in docs['overview.md']
        and '## Placing an order\nTrigger: `POST /api/orders` -> `OrderController.create`' in docs['flows.md'] and '```mermaid' in docs['flows.md']
        and '1. **RISK-TEXT** (`OrderServiceImpl.placeOrder`): money is rounded twice' in docs['risks.md']
        and '## Questions for the previous team\n- Who uses the legacy servlet?' in docs['risks.md'],
    'docs: a missing field leaves its section out, numbering closes up, the warning names it; an old-format answer and an answer citing no names are reported':
        partial_case() == (True, True, True, True),
    'docs: each handler links to its line in the repo, relative to the page':
        handler_link == '[`OrderController.create`](../../src/main/java/com/acme/shop/domain/Order.java#L12)'
        and re.search(r'\| \[`OrderController\.create`\]\(\.\./src/main/java/com/acme/shop/web/OrderController\.java#L\d+\) \|', docs['api.md']) is not None
        and re.search(r'\[`create`\]\(\.\./\.\./src/main/java/com/acme/shop/web/OrderController\.java#L\d+\) \(line \d+\)', docs['api.md']) is not None,
    'docs: a file two folders up is not linked as the repo\'s': deep_link == '`README.md`',
    'docs: the overview\'s "How it works" fields drawn as a Mermaid chart, callers to system to what it uses':
        '## 3. How it works\n```mermaid\nflowchart LR\n  C["shop front end"] --> S["the order service"]\n  S --> U0["Database: PostgreSQL"]\n'
        '  S --> U1["Payments: a card gateway"]\n```' in docs['overview.md'],
    'docs: the overview explains key terms in their own section':
        '## 5. Key terms\n- **Facade:** TERM-TEXT' in docs['overview.md'],
    'docs: Key facts name each config file once, with where its copies sit, not full paths':
        '- Config files: `application.yml` (src/main/resources). Keys: see [integrations]' not in docs['overview.md']
        and re.search(r'- Config files: `application\.yml`[^\n]*\. Keys: see \[integrations\]', docs['overview.md']) is not None,
    'docs: Key facts name the databases the config files connect to':
        '- Database (from config files): PostgreSQL (main config)' in docs['overview.md'],
    'docs: Key facts say how active the repo is and how many test classes it has':
        re.search(r'- Activity: (no commits|\d+ (or more )?commits) in the 12 months before this analysis ran\. Tests: \d+ test classes\.',
                  docs['overview.md']) is not None,
    'docs: with several repos, How it works shows each as a box, linked by the calls and messages found between them':
        '  subgraph S["the order service"]\n    R0["mock"]\n    R1["mock-notifier"]\n'
        '    R0 -->|"POST /api/notifications/{id}/resend"| R1\n    R0 -->|"orders.paid"| R1\n  end\n  C --> R0' in multi_overview(),
    'docs: controller and entity notes placed': '| [OrderController](#ordercontroller) | `/api/orders` | 4 | CTRL-NOTE |' in docs['api.md']
        and 'ENT-NOTE' in docs['data-model.md'],
    'docs: endpoint reaches tables through interface and inherited repo calls': '| GET | `/api/orders/{id}` | [`get`](../../src/main/java/com/acme/shop/web/OrderController.java#L20) (line 20) |  | orders |' in docs['api.md']
        and '| POST | `/api/orders` | [`create`](../../src/main/java/com/acme/shop/web/OrderController.java#L15) (line 15) | order_items, orders, stock |  | JdbcTemplate, RestTemplate |' in docs['api.md'],
    'docs: enum values and listener in reference': 'status values: CREATED, PAID, SHIPPED, EXPIRED, CANCELLED' in docs['data-model.md']
        and 'warehouse.restock' in docs['integrations.md'] and 'LegacyDiscountCalculator' in docs['risks.md'],
    'lambda handler is an entry point with its event type': entries.get('PointsAwardHandler#handleRequest(SQSEvent,Context)') == {'kind': 'lambda', 'detail': 'SQSEvent'},
    'DynamoDB entities: tables and keys (SDK v1 and v2)': {n['name']: (n.get('table'), n.get('keys')) for n in g['nodes'] if n.get('keys')} == {
        'LoyaltyAccount': ('loyalty_accounts', {'partition': 'customerId', 'sort': 'program'}),
        'LoyaltyAudit': ('loyalty_audit', {'partition': 'customerId', 'sort': 'timestamp'})},
    'DynamoDB reads and writes per method': next(n for n in g['nodes'] if n['id'].endswith('LoyaltyStore#addPoints(LoyaltyAccount,long)')).get('sql')
        == [{'op': 'DYNAMODB WRITE', 'tables': ['loyalty_accounts', 'loyalty_audit']}],
    'docs: reading order is overview, architecture, data model, flows, risks; api and integrations are look-up':
        '[1-architecture](1-architecture.md) > [2-data-model](2-data-model.md) > [3-flows](3-flows.md) > [4-risks](4-risks.md) | Look up: [5-api](5-api.md)'
        in docs['overview.md'] and '[data-model](2-data-model.md)' in docs['flows.md']
        and mnames == ['0-overview.md', '1-architecture.md', '2-data-model.md', '3-flows.md', '4-risks.md', '5-api.md', '6-integrations.md'],
    'docs: a page from an earlier numbering is removed on the next run': not stale_left(),
    'docs: files docs.py did not write are never deleted or overwritten': own_files_kept() == (
        ['1-setup.md', 'README.md', 'api.md'], 0, 1, True, True),
    'docs: lambda reaches DynamoDB tables; keys in data model': '| lambda | SQSEvent | [`PointsAwardHandler.handleRequest`](../../src/main/java/com/acme/shop/lambda/PointsAwardHandler.java#L17)' in docs['api.md']
        and 'loyalty_accounts, loyalty_audit' in docs['api.md'] and 'DynamoDB keys: partition `customerId`, sort `program`' in docs['data-model.md'],
    'source pinned: commit and versions': len(g.get('source', {}).get('commit') or '') == 40 and g['build']['modules'][0]['java'] == '17'
        and g['build']['modules'][0]['spring_boot'] == '3.2.5' and 'Java 17, Spring Boot 3.2.5' in docs['overview.md'],
    'change hotspots from git history': [(h['file'], h['commits'], h['fixes']) for h in g.get('source', {}).get('hotspots', [])][:1]
        == [('src/main/java/com/acme/shop/service/InventoryService.java', 2, 1)] and '| file | commits | fixes | last change |' in docs['risks.md'],
    'citations: invented name flagged, real one not': '`OrderServiceImpl.refundEverything` (not found in code)' in docs['overview.md']
        and '`OrderServiceImpl.placeOrder` (not found' not in docs['overview.md'] and '| overview.what_it_does | `OrderServiceImpl.refundEverything` | member | **NO** |' in citations
        and 'citations.md' not in docs,
    'citations: written next to the graph, not in the docs folder or above it': citations_place(answer_text) == ['out/.work/citations.md'],
    'multi-repo: Feign call and Kafka topic (via a constant) linked across repos': sorted(
        (x['kind'], x['via'], x['from'].split('.')[-1], x['to'].split('.')[-1], x['cross_repo']) for x in mg.get('links', [])) == [
        ('http', 'POST /api/notifications/{id}/resend', 'NotifierClient#resend(Long)', 'ResendController#resend(String)', True),
        ('message', 'orders.paid', 'OrderEventPublisher#publishOrderPaid(Order)', 'OrderPaidListener#onOrderPaid(String)', True)],
    'multi-repo: Feign method is not an entry point; external URL reported unmatched': not any(
        n.get('entry') for n in mg['nodes'] if 'NotifierClient#' in n['id']) and "['POST /charges']" in run_multi.stdout,
    'multi-repo docs: endpoint reaches the other repo table; links table; files prefixed by repo': 
        '| POST | `/api/support/orders/{id}/resend-receipt` | [`resendReceipt`](../../mock/src/main/java/com/acme/shop/web/SupportController.java#L26) (line 26) | notifications' in mdocs.get('api.md', '')
        and '| http | `POST /api/notifications/{id}/resend` | `NotifierClient.resend` | `ResendController.resend` | yes |' in mdocs.get('integrations.md', '')
        and '`mock-notifier/src/main/java/com/acme/notifier/web/ResendController.java`' in mdocs.get('api.md', ''),
    'kotlin: endpoint, constructor injection, top-level function, Kotlin->Java call': mg and {
        (e['kind'], e['src'].split('.')[-1], e['dst'].split('.')[-1]) for e in mg['edges'] if 'receipt' in e['src']} >= {
        ('calls', 'ReceiptController#show(String,Long)', 'ReceiptService#render(String,Long)'),
        ('calls', 'ReceiptService#render(String,Long)', 'ReceiptKt#formatAmount(Long)'),
        ('calls', 'ReceiptService#render(String,Long)', 'NotificationLog#record(String,String)'),
        ('has_field', 'ReceiptController', 'ReceiptService')}
        and next(n for n in mg['nodes'] if n['id'].endswith('ReceiptController#show(String,Long)')).get('entry') == {'kind': 'http', 'verb': 'GET', 'path': '/api/receipts/{orderId}'},
    'kotlin docs: Kotlin endpoint reaches the table written by Java code': '| GET | `/api/receipts/{orderId}` | [`show`](../../mock-notifier/src/main/kotlin/com/acme/notifier/receipt/ReceiptController.kt#L14) (line 14) | notifications |  | JdbcTemplate |' in mdocs.get('api.md', ''),
    'deskcheck: questions follow a write endpoint across repos': '`POST /webhooks/payment`' in desk_prompt and '<doc name="5-api.md">' in desk_prompt,
    'deskcheck: the reader also gets the reference pages': '<doc name="reference/api.md">' in desk_prompt,
    'deskcheck: grading counts named classes, tables, gaps, and lists what was missed':
        '| 3/8 | 1/3 | 1 | `EmailNotificationService`' in desk and '`SmsGateway`' in desk and '| 3/4 | 1/2 | 0 |' in desk
        and '- Q1: the docs do not say what happens after the payment event is published' in desk,
    'docs: @ModelAttribute method counts for every handler; path column lists classes nearest first':
        '| [`resendReceipt`](../../mock/src/main/java/com/acme/shop/web/SupportController.java#L26) (line 26) | notifications | orders | JdbcTemplate | NotifierClient, OrderRepository, ResendController, NotificationLog |' in mdocs.get('api.md', ''),
    'docs: JPQL entity name shown as its table in the SQL tables list':
        '| `orders` | SELECT in `OrderRepository.findWithItems` |' in mdocs.get('data-model.md', '') and '| `Order` |' not in mdocs.get('data-model.md', ''),
    'docs: generic base service binds its entity (E=OrderItem -> order_items written); other overrides of the base method not followed':
        'ItemImportJob.java) | order_items |  |  | OrderItemService, EntityServiceBase |' in mdocs.get('api.md', ''),
    'docs: call on a Spring Data repository reaches its custom fragment Impl (no concrete subtype of the repository)':
        'ArchiveReportJob.java) |  | item_archive | JdbcTemplate | OrderItemRepository, OrderItemRepositoryImpl |' in mdocs.get('api.md', ''),
    'docs: JPA cascade: save follows ALL/PERSIST/MERGE transitively, delete follows ALL/REMOVE; no cascade, REFRESH or REMOVE-on-save do not count':
        cascade_case() == ({'A', 'B', 'M'}, {'A', 'B', 'R'}),
    'ask: prompt gives the model writes / only reads per entry point':
        '- POST /api/orders `OrderController.create`: writes order_items, orders, stock; only reads -' in prompt
        and '- GET /api/orders/{id} `OrderController.get`: writes -; only reads orders' in prompt,
    'cite: library calls, abbreviated file paths, bare verbs and constants are not flagged; invented ones are':
        cite_cases(mg) == ([], []),
    'readable api page: grouped by area, one short row per endpoint, link to the reference':
        '| `POST /api/orders` | order_items, orders, stock | [`OrderController.create`](../mock/src/main/java/com/acme/shop/web/OrderController.java#L15) |' in mpages.get('api.md', '')
        and '## Order' in mpages.get('api.md', '') and '](reference/api.md)' in mpages.get('api.md', '')
        and 'goes through (nearest first)' not in mpages.get('api.md', ''),
    'diagrams: layers in architecture, how the tables connect in data model':
        '```mermaid\nflowchart TD' in mpages.get('architecture.md', '') and 'controllers (' in mdocs.get('architecture.md', '')
        and '## How the tables connect' in mpages.get('data-model.md', '') and '  Order --> OrderItem\n' in mpages.get('data-model.md', ''),
    'diagrams: the layer picture draws a call on an interface to the classes behind it, with no box for the interface':
        'services (6): business logic' in docs['architecture.md'] and 'controllers --> services' in docs['architecture.md']
        and 'DB[("database: PostgreSQL")]' in docs['architecture.md'],
    'docs: the architecture page opens with its sections linked, and gives one line per layer':
        docs['architecture.md'].split('\n')[3] == '**On this page:**'
        and '1. [How a request moves through the code](#how-a-request-moves-through-the-code): ' in docs['architecture.md']
        and '2. [Each layer in detail](#each-layer-in-detail): ' in docs['architecture.md']
        and '## Each layer in detail\n- **Controllers:** take requests in `com.acme.shop.web` and call services.\n' in docs['architecture.md'],
    'docs: layers stacked in request order by the walked class that bears their name, data layers last, the rest beside':
        stack_case() == ([('Controllers', 'OrderController', ''), ('Order services', 'OrderServiceImpl', 'logic.'),
                          ('Repositories', 'OrderRepository', 'data.'), ('Entities', '', 'rows.')], [('Mappers', 'convert.')])
        and getattr(diagrams_py, 'layer_stack', lambda *a: [])([('Controllers', 'OrderController'), ('Entities', '')], ['Mappers']) == [
            '```mermaid', 'flowchart TD', '  L0["Controllers<br/>e.g. OrderController"]', '  L1["Entities"]', '  L0 --> L1',
            '  subgraph SIDE["used along the way"]', '    direction TB', '    S0["Mappers"]', '  end', '```'],
    'docs: shared concerns and pattern breaks are tables to scan, a blank line above each; pattern breaks are with the risks':
        "## Shared concerns\nHandled once for the whole app, not in each feature:\n\n| Concern | How it's done |\n|---|---|\n| Security | None found |" in docs['architecture.md']
        and "## Where the code breaks its own pattern\nPlaces that do not work like the rest of the code: check them before you change them.\n\n"
            "| Where | What's odd |\n|---|---|\n| `OrderController.rounding` | Skips the service. |" in docs['risks.md'],
    'docs: entities by package area, each area its diagram and its entities with their tables and what writes them; tables with no entity class last':
        'Jump to: [Domain (2)](#domain-2) · [Loyalty (2)](#loyalty-2)\n\n### Domain (2)\n\n<details>\n<summary>Tables: Order, OrderItem</summary>\n\n'
        '| entity | table | meaning | written by (entry points) |\n|---|---|---|---|\n'
        '| [Order](reference/data-model.md#order) | `orders` | ENT-NOTE | `OrderExpiryJob.run`, `OrderController.cancel` +2 |' in docs['data-model.md']
        and '"Written by" names the entry points' in docs['data-model.md']
        and docs['data-model.md'].split('# Data model reference')[0].count('```mermaid') == 1  # one picture holds all: none per area
        and '## Tables with no entity class (3)\n' in docs['data-model.md'] and '| `stock` | - |' in docs['data-model.md'],
    'docs: outside calls leave out framework and JDK classes, and name them once below':
        '| `RestTemplate` | org.springframework.web.client | postForObject | Mailer |' in (ic := area_case('6-integrations.md'))
        and '| `Environment`' not in ic
        and 'Not listed, because they run inside the application (framework and JDK): `Environment`.' in ic,
    'docs: integrations open with their sections; config keys grouped by first word, the tests\' config last; '
    'key readers and profile switches in separate tables':
        '**On this page:**\n1. [Outside calls](#outside-calls): ' in ic
        and '### `src/main/resources/application.properties`\n\n| group | keys |\n|---|---|\n| `-` | `port` |\n| `mail` | `url`, `from` |\n\n'
            '### `src/test/resources/application.properties` (tests only)\n\n| group | keys |\n|---|---|\n| `mail` | `url` |' in ic
        and '## Classes that read config\n| class | keys |\n|---|---|\n| `OrderServiceImpl` | `orders.expiry-minutes` |' in docs['integrations.md']
        and '## Classes that run only under a profile or setting\n| class | condition |\n|---|---|\n| `SmsNotificationService` | `@Profile("sms")` |'
            in docs['integrations.md'],
    'docs: one picture links the areas; a link table is drawn as the many-to-many link it is; an embedded class says which tables hold it':
        '## How the tables connect\n' in (ac := area_case()) and '  Person -->|buyer| Invoice\n' in ac and '+\u00a0InvoiceLine"]' in ac
        and '  Person <-->|PERSON_TEAM| Team\n' in ac and 'Join tables: `PERSON_TEAM` links `Person` and `Team`.' in ac
        and '| [Address](reference/data-model.md#address) | inside `INVOICE`, `PERSON` |  | - |' in ac
        and '| [Person](reference/data-model.md#person) | `PERSON` |  | no entry point reaches it |' in ac and 'Address' not in ac.split('```mermaid')[1].split('```')[0]
        and '1 join table (linking two entities' in ac,
    'docs: entities that all sit in one package are grouped by how they link, each group named after its most-linked entity':
        (lk := linked_case())[0] == ['## The main tables', '## Look up a table', 'Jump to: [Member (8)](#member-8) · [Order (8)](#order-8) · [Other (2)](#other-2)',
                                     '### Member (8)', '### Order (8)', '### Other (2)']
        and 'so they are grouped by how they point to each other, each group named after its most-linked entity' in lk[1],
    'diagrams: an arrow goes from the one to the many; an id field is a dotted link; only a table of its own is listed in a box':
        link_case() == ([('Customer', 'Order', '-.->', 'customerId'), ('Customer', 'Tag', '<-->', ''), ('Order', 'OrderLine', '-->', ''),
                         ('Order', 'Receipt', '---', ''), ('Role', 'Customer', '-->', ''), ('Role', 'User', '-->', '')],
                        {'OrderLine': 'Order'}, {'Order': ['parent']}),
    'docs: a field the class fills in memory is no link, and the reference says it is not stored':
        not re.search(r'Team .*Invoice|Invoice .*Team', ac.split('```')[1]) and (ar := area_case('reference/data-model.md')).count(': Team (not stored)') == 3
        and 'Team -> Team' not in ar and 'buyer -> Person' in ar,
    'digest: each table with its field names, links with their target, the most linked first when the budget cuts':
        table_fields_case() == ({'p.Bill': 'lines -> Line, payer -> Person', 'p.Line': 'sku', 'p.Person': 'name', 'p.Alone': 'note'},
                                {'p.Bill': 'lines -> Line, payer -> Person', 'p.Line': 'sku', 'p.Person': 'name'}),
    'docs: the data model opens with the story, then the picture; the rest is folded for looking up':
        docs['data-model.md'].index('## What to understand first\n\n1. STORY-TEXT') < docs['data-model.md'].index('## How the tables connect')
        < docs['data-model.md'].index('<summary>How to read the pictures</summary>') < docs['data-model.md'].index('## Look up a table')
        and 'What to understand first' not in lk[1] and story_case() == {'A', 'B', 'D'}
        and len(re.findall(r'\["<b>', lk[1].split('```')[1])) == 7,
    'diagrams: an id field is a link by class or table name, whatever the shared prefix, suffix or role':
        id_link_case() == ([('FeeEntity', 'AccountEntity', ['acctId']), ('FeeEntity', 'TradeLegEntity', ['tradeLegID']),
                            ('TradeEntity', 'AccountEntity', ['fromAccountId', 'toAccountId']), ('TradeLegEntity', 'TradeEntity', ['trade_id'])], []),
    'docs: entities that link only by id fields are grouped the same way as declared ones':
        linked_case(by_id=True)[0] == lk[0],
    'docs: every table the story names has a box, linked or not; a story whose tables do not link leaves the most linked ones':
        '["<b>Payment</b>"]' in (tp := id_page(CHAIN, '`Product`, `Carrier`, `Payment`').split('```')[1]) and '|productId| Carrier' in tp
        and '## The main tables' in (lp := id_page(CHAIN, '`Customer`, `Product`, `Depot`')) and 'How to read the pictures' in lp,
    'diagrams: a table a few others point to is drawn, however few the groups':
        '  Order -.->|orderId| Payment\n' in (hp := id_page(HEADS, '`Order`, `Payment`, `Shipment`, `Invoice`')) and 'Not drawn' not in hp,
    'docs: one area with too many tables for the opening picture is folded like any other':
        lp.count('```mermaid') == 2 and '<details>\n<summary>Picture and tables</summary>\n\n```mermaid' in lp,
    'diagrams: a first word most tables share still counts: OrderLine is listed in Order, and productLineId is no OrderLine':
        diagrams_py.parts(diagrams_py.links(oe := id_ents({'Order': 'customerId', 'OrderLine': 'orderId', 'OrderNote': 'orderId', 'OrderTax': 'orderId', 'Customer': ''}), [], [], {}), oe)
        == {'OrderLine': 'Order', 'OrderNote': 'Order', 'OrderTax': 'Order'}
        and diagrams_py.id_links(id_ents({'OrderHeader': '', 'OrderLine': '', 'OrderNote': '', 'Shipment': 'productLineId'})) == [],
    'diagrams: a parent kept as an id is a row of the same table; the id of the entity itself is not':
        getattr(diagrams_py, 'id_targets', diagrams_py.id_links)(ce := id_ents({'Category': 'categoryId parentCategoryId'})) == {('Category', 'parentCategoryId'): 'Category'}
        and diagrams_py.self_links(ce) == {'Category': ['parentCategoryId']},
    'docs: the key explains the arrow from A to B when every arrow has a name':
        '`A --> B`: one A has many B' in '\n'.join(docs_py.data_model_md([{'name': n, 'table': n, 'package': 'p', 'fields': f} for n, f in (
            ('Shop', {}), ('Bike', {'owner': {'type_raw': 'Shop', 'static': False, 'annotations': []}}))], [], {}, lambda t: '', None, {})),
    'diagrams: with no packages to tell domains apart, an entity pointed to from most groups is a hub':
        hub_case() == ['S'],
    'docs: the risks page opens with its sections, lists unused code by class, and says so under the gaps when there is no history':
        docs['risks.md'].startswith('# Risks') and '**On this page:**\n1. [Top risks](#top-risks): what could break' in docs['risks.md']
        and '6. [Analysis gaps](#analysis-gaps): ' in docs['risks.md']
        and '| class | unused |\n|---|---|\n| `LegacyDiscountCalculator` | whole class |\n| `Order` | `addItem` |' in docs['risks.md']
        and '- type ' not in docs['risks.md'] and '## Change hotspots' not in (nh := no_history_risks())
        and '- No change hotspots: no commits in the last 12 months.' in nh,
    'docs: the flows page says it is a selection, with how many entry points the code has and how many change data':
        re.search(r'_A selection, not all of them: the model picked 1 of the flows that matter most for a newcomer, write paths first\. '
                  r'The code has \d+ entry points \(\d+ HTTP endpoints, \d+ other\), \d+ of which change data\. Every one, with the '
                  r'tables it writes and reads: \[api\]\(5-api\.md\)\._', docs['flows.md']) is not None,
    'docs: a pattern break written "`Name`: what" or "`A` / `B`: what" splits into its names and the rest, no stray colon':
        "| `A.b` | Is odd. |" in where_case() and "| `C` / `D` | Two of one name. |" in where_case(),
    'docs: the flows page opens with each flow linked and what starts it, without the handler':
        flows_contents_case() == ['**On this page:**', '1. [Placing an order](#placing-an-order): `POST /api/orders`',
                                  '2. [Two triggers](#two-triggers): `POST /a`; `PUT /b`', '3. [No trigger](#no-trigger)', ''],
    'docs: the first flow is walked down the layers by its real calls, drawn as what each layer hands the next and gets back':
        '**One real request: what each layer hands the next** (Placing an order; types from the code, every step in [flows](3-flows.md)):' in docs['architecture.md']
        and "```mermaid\n%%{init: {'sequence': {'mirrorActors': false}}}%%\nsequenceDiagram\n" in docs['architecture.md']
        and '  participant P0 as OrderController (controller)\n  participant P1 as OrderServiceImpl (service)\n'
            '  participant P2 as OrderRepository (repository)\n  participant DB as database\n'
            '  U->>P0: POST /api/orders + CreateOrderRequest (API model)\n  P0->>P1: placeOrder(CreateOrderRequest (API model))\n'
            '  P1->>P2: save()\n  P2->>DB: writes order_items, orders, stock\n  P1-->>P0: Order (entity)\n  P0-->>U: Order (entity)\n```' in docs['architecture.md'],
    'diagrams: a flow with an endpoint trigger gets its call diagram and the tables it writes':
        all(x in flow_diagram_case(mg) for x in ('```mermaid', 'T(["POST /api/orders"])', 'OrderController --> OrderServiceImpl',
                                                  'flow writes: order_items, orders, stock')),
    'extract: no git on PATH is a warning, not a crash': no_git_case() == (0, True, False),
    'graph names its stack; the core holds no Spring names (they are in spring/rules.py)':
        g['meta'].get('stack') == 'spring' and core_stack_words() == [],
    'ask: task lists controllers and entities': 'Controllers: OrderController, PaymentWebhookController, SupportController' in prompt and 'Entities: LoyaltyAccount, LoyaltyAudit, Order, OrderItem' in prompt,
}
for name, ok in checks.items():
    print(('PASS ' if ok else 'FAIL ') + name)
sys.exit(0 if all(checks.values()) else 1)
