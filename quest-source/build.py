"""Build quest/index.html from plan/, lessons/ and library/.   Usage: python build.py [output.html]
Needs: pip install markdown. Stops if a link, topic or date doesn't check out."""
import datetime as dt, html, json, os, re, subprocess, sys
from pathlib import Path
import markdown
HERE = Path(__file__).parent
LIB, OUT = HERE / "library", Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "quest/index.html"
subprocess.run([sys.executable, str(HERE / "genplan.py")], check=True, cwd=HERE)
SITE = [
 ("The plan", [("plan", "The plan on one page", "PLAN-30-SEP-2027.md"), ("certificates", "Certificates", "02-certifications.md")]),
 ("Topics", [("python-git", "Python, backend and Git", "concepts/01-python-backend-git.md"), ("maths", "The maths you need", "concepts/20-maths-you-need.md"), ("ml", "Statistics and ML", "concepts/10-statistics-classical-ml.md"), ("experiments", "Experiments and product sense", "concepts/21-experiments-causal-product.md"), ("mlops", "MLOps and deployment", "concepts/11-mlops-deployment.md"), ("cloud", "Cloud, Kubernetes, DevOps", "concepts/15-cloud-kubernetes-devops.md"), ("azure", "Azure and Databricks", "concepts/19-azure-databricks.md"), ("sql-bi", "SQL, analytics and BI", "concepts/13-sql-analytics-bi.md"), ("data-engineering", "Data engineering", "concepts/14-data-engineering.md"), ("llms", "How LLMs work", "concepts/02-how-llms-work.md"), ("llm-apis", "LLM APIs and context", "concepts/03-llm-apis-context.md"), ("rag", "RAG", "concepts/04-rag.md"), ("evals", "Evals and observability", "concepts/08-evals-observability.md"), ("agents", "Agents", "concepts/05-agents.md"), ("mcp", "MCP and skills", "concepts/07-mcp-and-skills.md"), ("multimodal", "Vision, documents, voice", "concepts/18-multimodal-vision-voice.md"), ("security", "Security", "concepts/09-security.md"), ("governance", "Governance, privacy, cost", "concepts/23-governance-privacy-cost.md"), ("deep-learning", "Deep learning and PyTorch", "concepts/17-deep-learning-pytorch.md"), ("serving", "Serving and fine-tuning", "concepts/06-serving-finetuning.md"), ("system-design", "AI system design", "concepts/12-ai-system-design.md"), ("distributed", "Distributed systems", "concepts/22-distributed-systems-backend.md"), ("communication", "Working with people", "concepts/24-communication.md"), ("coming-2027", "What's coming in 2027", "concepts/16-coming-in-2027.md")]),
 ("Interview questions", [("questions-llm-rag", "LLMs and RAG", "interview/01-llm-rag.md"), ("questions-agents", "Agents, MCP, security", "interview/02-agents-mcp-security.md"), ("questions-ml", "Statistics and ML", "interview/03-ml-stats.md"), ("questions-mlops", "MLOps and data", "interview/04-mlops-data-engineering.md"), ("questions-code", "SQL and Python", "interview/05-sql-python.md"), ("questions-cloud", "Cloud and DevOps", "interview/07-cloud-devops.md"), ("questions-deep", "Deep learning, Azure, experiments", "interview/08-deep-learning-azure-experiments.md"), ("questions-behaviour", "Behavioural and projects", "interview/06-behavioural-and-projects.md")]),
 ("Projects", [("projects", "Project briefs", "projects/PROJECTS.md"), ("tough", "Flagship and tough projects", "projects/TOUGH-AND-FLAGSHIP.md"), ("starter-code", "Starter code", "projects/starter-code/README.md"), ("tools", "Repos and tools", "03-repos-and-tools.md")]),
 ("Career", [("github", "GitHub plan", "career/github-plan.md"), ("linkedin", "LinkedIn plan", "career/linkedin-plan.md"), ("jobs", "Job search", "career/job-search.md")]),
]
SLUG = {f: s for _, items in SITE for s, _, f in items}
FOLDERS = {"concepts": "python-git", "interview": "questions-llm-rag", "projects/starter-code": "starter-code"}
unresolved = []
def anchor(slug, text): return slug + "--" + (re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>|&\w+;", "", text).lower()).strip("-") or "part")
def link(m, base):
    text, url = m[1], m[2]
    if re.match(r"https?:|#", url): return m[0]
    path = os.path.normpath(os.path.join(base, url.split("#")[0]))
    slug = SLUG.get(path) or FOLDERS.get(path) or ("starter-code" if path.startswith("projects/starter-code") else None)
    if slug: return f"[{text}](#{slug})"
    unresolved.append((base, url)); return text
def tidy(t):
    """Blank lines around lists and tables, which Python-Markdown needs and the source omits."""
    out, code = [], False
    item = re.compile(r"\s*(?:[-*]|\d+\.)\s")
    for line in t.split("\n"):
        if line.startswith("```"):
            code = not code
            if code and out and out[-1].strip(): out.append("")
        elif not code and out and out[-1].strip():
            a, b = bool(item.match(out[-1])), bool(item.match(line))
            if (b and not a) or (a and not b and line.strip() and not line.startswith(" ")) or (line.startswith("|") and not out[-1].startswith("|")): out.append("")
        out.append(line)
    return "\n".join(out)
def md(t):
    h = markdown.markdown(tidy(t), extensions=["tables", "fenced_code", "nl2br", "sane_lists"])
    h = re.sub(r"<li>(<p>)?\[ \] ", r'<li>\1<span class="box"></span>', h)
    h = re.sub(r"<pre>.*?</pre>", lambda m: f'<div class="code">{m[0]}</div>', h, flags=re.S)
    h = re.sub(r'<a href="http', r'<a target="_blank" rel="noopener" href="http', h)
    return re.sub(r"<table>(.*?)</table>", r'<div class="scroll"><table class="stack">\1</table></div>', h, flags=re.S)
def questions(t, slug):
    parts = re.split(r"(?m)^(?=\*\*\d+\.)|^(?=#{2,3} )|^(?=\*\*(?:pandas|Algorithms):)", t)
    out, n = [], 0
    for p in parts:
        m = re.match(r"\*\*(\d+)\.\s*(.*?)\*\*[ ]?(.*)", p, re.S)
        if not m: out.append(md(p)); continue
        num, q, a = m.groups()
        if not q: q, a = a.split("?", 1); q += "?"; a = a.strip().strip("*")
        elif re.match(r"\*\(.*?\)\*", a): note, a = re.match(r"\*(\(.*?\))\*(.*)", a, re.S).groups(); q += " " + note
        n += 1
        out.append(f'<details data-c="{slug}-{num}"><summary>{num}. {md(q)[3:-4]}</summary><div>{md(a.strip())}</div></details>')
    return "".join(out), n
def page(slug, name, file):
    t = (LIB / file).read_text(encoding="utf-8")
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: link(m, os.path.dirname(file)), t)
    title = re.search(r"^# (.+)", t, re.M)[1]
    t = t.replace("# " + title, "", 1); title = re.sub(r"^\d+\.\s*", "", title); count = 0
    if file.startswith("interview/") and "06-" not in file:
        body, count = questions(t, slug); body = '<p><button class="all">Show all answers</button></p>' + body
    else: body = md(t)
    seen = set()
    def head(m):
        i = anchor(slug, m[2])
        while i in seen: i += "-2"
        seen.add(i); return f'<h{m[1]} id="{i}">{m[2]}</h{m[1]}>'
    body = re.sub(r"<h([23])>(.*?)</h\1>", head, body)
    if slug == "starter-code":
        for f in sorted((LIB / "projects/starter-code").glob("0*.py")):
            body += f'<h2 id="{anchor(slug, f.stem)}">{f.name}</h2><div class="code"><pre><code>{html.escape(f.read_text(encoding="utf-8"))}</code></pre></div>'
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = '<div class="toc">' + " ".join(f'<a href="#{i}">{re.sub("<[^>]+>", "", h)}</a>' for i, h in heads) + "</div>" if len(heads) > 3 else ""
    return f'<article class="doc" data-p="{slug}" hidden><p class="back"><a href="#library">Library</a></p><h1>{html.escape(title, quote=False)}</h1>{toc}{body}</article>', count
# ---- checks on the plan
P = json.loads((HERE / "plan/plan.json").read_text(encoding="utf-8")); S = json.loads((HERE / "plan/slots-2027.json").read_text(encoding="utf-8")); C = json.loads((HERE / "plan/coverage.json").read_text(encoding="utf-8"))
E = json.loads((HERE / "plan/events.json").read_text(encoding="utf-8"))
E |= json.loads((HERE / "plan/event-rules.json").read_text(encoding="utf-8"))
slugs = set(SLUG.values()); names = {}; day = None; err = []
for l in P["levels"]:
    a, b = dt.date.fromisoformat(l["start"]), dt.date.fromisoformat(l["end"])
    if day and a != day + dt.timedelta(1): err.append(f"gap before level {l['n']}")
    day = b
    if l["exam"] and not a <= dt.date.fromisoformat(l["exam"]["by"]) <= b: err.append(f"exam date outside level {l['n']}")
    weeks = ((b - a).days + 1) / 7
    if sum(l["hours"].values()) > weeks * P["hoursPerWeek"] + .5: err.append(f"level {l['n']} has too many hours")
    if l["build"]["page"] not in slugs: err.append(l["build"]["page"])
    for t in l["topics"]:
        if t["page"] not in slugs: err.append(f"{t['name']}: no page {t['page']}")
        if t["name"] in names: err.append("twice: " + t["name"])
        names[t["name"]] = t["id"]
if len(S["slots"]) != len(P["levels"]) or [s["level"] for s in S["slots"]] != list(range(1, 13)): err.append("need one slot per level, in order")
for d in C["demand"]:
    err += [f"coverage: {x}" for x in d[2] if x not in names]; d[2] = [names[x] for x in d[2] if x in names]
for e in C["exams"]:
    for a in e["areas"]: err += [f"exam: {x}" for x in a[2] if x not in names]; a[2] = [names[x] for x in a[2] if x in names]
for e in E["events"]:
    if not (e.get("id") and e.get("name") and str(e.get("url")).startswith("https://")): err.append(f"event: {e}")
    if not dt.datetime.fromisoformat(e["due"]).tzinfo: err.append(f"no time zone: {e['name']}")
if len({e["id"] for e in E["events"]}) != len(E["events"]): err.append("two events share an id")
nav, pages, total = "", "", 0
for group, items in SITE:
    nav += f"<section><h2>{group}</h2><ul>"
    for slug, name, file in items:
        nav += f'<li><a href="#{slug}">{html.escape(name, quote=False)}</a></li>'; h, c = page(slug, name, file); pages += h; total += c
    nav += "</ul></section>"
# ---- lessons: one per topic, plus the 2027 radar
SRC = json.loads((HERE / "lessons/sources.json").read_text(encoding="utf-8")); LESSONS, RADAR, words = "", [], 0
STEP = ["How it works", "Do it", "Traps", "Prove it"]
want = {t["id"] for l in P["levels"] for t in l["topics"]}; have = set()
for f in sorted((HERE / "lessons").glob("*.md")):
    parts = re.split(r"(?m)^## (t\d+-\d+|[nx]\d+)$", f.read_text(encoding="utf-8"))
    for lid, text in zip(parts[1::2], parts[2::2]):
        if lid in have: err.append("two lessons: " + lid)
        have.add(lid); words += len(text.split()); meta = dict(re.findall(r"(?m)^(status|title): (.+)$", text)) if lid[0] in "nx" else {}
        if meta: text = re.sub(r"(?m)^(status|title): .+\n", "", text)
        bits = re.split(r"(?m)^### (How it works|Do it|Traps|Prove it|Go deeper)$", text.strip()); secs = []; idea = md(bits[0].strip()).replace("<p>", '<p class="idea">')
        if meta: RADAR.append({"id": lid, **meta, "lead": " ".join(re.split(r"(?<=[.?!])\s", re.sub(r"[*`]", "", bits[0].strip()))[:2])})
        if [b for b in bits[1::2] if b != "Go deeper"] != STEP: err.append(f"{lid}: sections {bits[1::2]}")
        for name, body in zip(bits[1::2], bits[2::2]):
            body = body.strip()
            if name == "Prove it":
                qa = re.findall(r"(?m)^Q: (.+)\nA: (.+)$", body)
                if len(qa) != 2: err.append(f"{lid}: {len(qa)} questions")
                h = "<p>Say each answer aloud before you open it. They also turn up later in the Arena.</p>" + "".join(f"<details><summary>{md(q)[3:-4]}</summary><div>{md(a)}</div></details>" for q, a in qa)
            elif name == "Go deeper":
                h = ""
                for line in body.split("\n"):
                    k, why = line.split(": ", 1)
                    if k not in SRC: err.append(f"{lid}: no source {k}"); continue
                    h += f'<li><a target="_blank" rel="noopener" href="{SRC[k][1]}">{html.escape(SRC[k][0], quote=False)}</a>{html.escape(why, quote=False)}</li>'
                h = f'<ul class="src">{h}</ul>'
            else: h = md(body)
            if name == "Do it" and "```" in body: h += '<p class="soft">Names the code doesn\'t define, such as your own data, model or client, are yours to fill in.</p>'
            if name == "How it works": name, h = "Learn", idea + "<h3>How it works</h3>" + h
            secs.append((name, h))
        LESSONS += f'<article data-l="{lid}">' + "".join(f'<section data-s="{n}">{h}</section>' for n, h in secs) + "</article>"
RADAR.sort(key=lambda r: (r["id"][0], int(r["id"][1:])))
err += [f"no lesson for {x}" for x in sorted(want - have)] + [f"lesson without a topic: {x}" for x in have - want if x[0] == "t"]
err += [f"slot lesson {s['lesson']}" for s in S["slots"] if s.get("lesson") and s["lesson"] not in have]
js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
out = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in (("LIBRARY", nav), ("PAGES", pages), ("PLAN", js(P)), ("SLOTS", js(S)), ("COVER", js(C)), ("EVENTS", js(E)), ("RADAR", js(RADAR)), ("LESSONS", LESSONS)): out = out.replace(f"@@{k}@@", v)
ids = set(re.findall(r'(?:data-p|data-v|id)="([^"]+)"', out))
bad = sorted({h for h in re.findall(r'href="#([^"$]+)"', out) if h != "now" and h not in ids and h not in have and not re.match(r"level-\d+$", h)})
missing = [str(p.relative_to(LIB)) for p in LIB.rglob("*.md") if str(p.relative_to(LIB)).replace("\\", "/") not in SLUG]
personal = re.findall(r"[\w.+-]+@(?:gmail|yahoo|outlook|hotmail)\.\w+|instagram\.com/\S+", out)
if err or bad or unresolved or missing or personal: raise SystemExit(f"Problems: {err} links {bad} {unresolved}; not in the menu {missing}; personal {personal}")
OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(out, encoding="utf-8")
print(f"{OUT}: {len(out)//1024} KB, {len(names)} topics, {len(have)} lessons ({words:,} words), {len(SLUG)} pages, {total} question cards")
