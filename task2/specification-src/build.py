#!/usr/bin/env python3
"""Build requirements/requirements-specification.pdf (IEEE Std 830-1998 SRS).

The requirements, use cases, and traceability data are read from the Markdown
artifacts in ../requirements, so the PDF stays consistent with them.
The hand-written chapters are in spec.tex (placeholders %%NAME%%).

Usage:  python3 build.py            (needs latexmk/pdflatex)
Figures: figures/*.pdf. Regenerate them after a model change with
         rsvg-convert -f pdf -o figures/goal-model.pdf ../requirements/models/goalModel.svg
         mmdc -i <diagram>.mmd -o figures/<diagram>.pdf   (Mermaid CLI)
"""
import re
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REQ = HERE.parent / "requirements"
BUILD = HERE / "build"

# ---------------------------------------------------------------- inline markup

UNICODE = {
    "≤": r"$\le$", "≥": r"$\ge$", "×": r"$\times$", "→": r"$\rightarrow$",
    "✓": r"yes", "⚠": r"!", "…": r"\dots{}",
}


def esc(s: str) -> str:
    out = []
    for ch in s:
        if ch in "&%$#_{}":
            out.append("\\" + ch)
        elif ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch == "^":
            out.append(r"\textasciicircum{}")
        elif ch in UNICODE:
            out.append(UNICODE[ch])
        else:
            out.append(ch)
    return "".join(out)


def md(s: str) -> str:
    """Convert inline Markdown (code, bold, italic, links) to LaTeX."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)          # links -> text
    s = s.replace("<br>", " ")
    parts = re.split(r"(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*)", s)
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            out.append(r"\texttt{" + esc(p[1:-1]) + "}")
        elif p.startswith("**") and p.endswith("**") and len(p) > 3:
            out.append(r"\textbf{" + esc(p[2:-2]) + "}")
        elif p.startswith("*") and p.endswith("*") and len(p) > 1:
            out.append(r"\emph{" + esc(p[1:-1]) + "}")
        else:
            out.append(esc(p))
    return re.sub(r'"([^"]*)"', r"``\1''", "".join(out))


def table_rows(text: str):
    """Yield the cells of every Markdown table row (header and separator skipped)."""
    lines = [l for l in text.splitlines() if l.strip().startswith("|")]
    for i, l in enumerate(lines):
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) or c == "" for c in cells):
            continue
        yield cells


# ---------------------------------------------------------------- functional

NOTE = re.compile(r"\s*\*\([^)]*I-\d+[^)]*\)\*")   # editorial notes like *(Merges former FR-04, I-01.)*


def functional():
    text = (REQ / "requirements/functional.md").read_text()
    terms = []
    m = re.search(r"## Terms\n(.*?)\n---", text, re.S)
    for cells in list(table_rows(m.group(1)))[1:]:
        terms.append((cells[0], cells[1]))

    out = []
    body = text[m.end():]
    for sec in re.split(r"\n(?=## \d+\. )", body):
        h = re.match(r"## \d+\. (.+)", sec.strip())
        if not h:
            continue
        out.append(r"\subsubsection{" + esc(h.group(1)) + "}")
        for blk in re.split(r"\n(?=\*\*FR-)", sec):
            r = re.match(r"\*\*(FR-[\d.]+) — (.+?)\.\*\*\s*(.*)", blk.strip(), re.S)
            if not r:
                continue
            rid, head, rest = r.groups()
            hm = re.match(r"(.+?) \((.+)\)$", head)
            title, prio = (hm.group(1), hm.group(2)) if hm else (head, "")
            rest = re.split(r"\n\*Trace:\*", rest)[0]
            rest = NOTE.sub("", rest).strip()
            out.append(req_block(rid, title, prio, rest))
    return terms, "\n".join(out)


def paragraphs(rest: str) -> str:
    """Convert a requirement body with optional '- ' bullet lists to LaTeX."""
    out, items = [], []
    for line in rest.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(r"\item " + md(line[2:]))
            continue
        if items:
            out.append("\\begin{itemize}\n" + "\n".join(items) + "\n\\end{itemize}")
            items = []
        if line:
            out.append(md(line))
    if items:
        out.append("\\begin{itemize}\n" + "\n".join(items) + "\n\\end{itemize}")
    return "\n".join(out)


def req_block(rid, title, prio, rest, extra=""):
    return ("\\begin{requirement}{" + esc(rid) + "}{" + md(title) + "}{" + esc(prio) + "}\n"
            + paragraphs(rest) + extra + "\n\\end{requirement}\n")


# ---------------------------------------------------------------- non-functional

def nonfunctional():
    text = (REQ / "requirements/non-functional.md").read_text()
    qm = []
    for l in text.splitlines():
        r = re.match(r"- \*\*(.+?) \((\w+) priority\) \[(.+?)\]:\*\* (.*)", l)
        if r:
            qm.append(r.groups())
    constraint = re.search(r"\*\*Constraint \(not an ISO/IEC 25010 characteristic\):\*\* (.*)", text).group(1)

    nfrs = {}
    for blk in re.split(r"\n(?=\d+\. \*\*NFR-)", text):
        r = re.match(r"\d+\. \*\*(NFR-\d+) — (.+?) \((.+?)\)\.\*\*\s*(.*)", blk.strip(), re.S)
        if not r:
            continue
        rid, title, cls, rest = r.groups()
        prio, _, quality = cls.partition("; ")
        c = re.search(r"\*\*Context:\*\* (.*?) \*\*Verification:\*\* (.*)", rest, re.S)
        statement = rest[:c.start()].strip()
        extra = ("\n\n\\textbf{Context:} " + md(c.group(1).strip())
                 + "\n\n\\textbf{Verification:} " + md(c.group(2).strip()))
        nfrs[rid] = dict(title=title, prio=prio, quality=quality,
                         tex=req_block(rid, title, prio + "; " + quality, statement, extra))
    return qm, constraint, nfrs


# ---------------------------------------------------------------- use cases

def conditions(text, meta, key):
    """Pre-/postconditions: a '#### <key>' bullet list or a table row."""
    m = re.search(r"#### " + key + r"\n(.*?)(?=\n#|\Z)", text, re.S)
    if m:
        return [re.sub(r"^[-*]\s*", "", l.strip()) for l in m.group(1).splitlines() if l.strip()]
    return [meta[key]] if meta.get(key) else []


def use_cases():
    out = []
    for f in sorted((REQ / "use-cases").glob("use-case-specification-*.md")):
        text = f.read_text()
        meta = {c[0]: c[1] for c in table_rows(text) if len(c) >= 2 and c[0]}
        rows = [("ID", meta.get("ID", "")), ("Name", meta.get("Name", "")),
                ("Actor", meta.get("Actor", "")), ("Goal", meta.get("Goal", "")),
                ("Description", meta.get("Description", "")),
                ("Relations", meta.get("Relations to other use cases", "")),
                ("Preconditions", conditions(text, meta, "Preconditions")),
                ("Postconditions", conditions(text, meta, "Postconditions"))]
        for label, key in (("Main scenario", "Main scenario"),
                           ("Alternatives", "Alternative scenario"),
                           ("Exceptions", "Exception scenario")):
            m = re.search(r"### " + key + r"\n(.*?)(?=\n### |\Z)", text, re.S)
            steps = [l.strip() for l in m.group(1).splitlines() if l.strip()] if m else []
            rows.append((label, steps))
        out.append(r"\subsection{" + esc(meta["ID"]) + " " + esc(meta["Name"]) + "}")
        out.append(r"\begin{tabularx}{\linewidth}{@{}>{\bfseries}P{3.3cm}Y@{}}\toprule")
        for label, val in rows:
            if isinstance(val, list):
                cell = r" \newline ".join(md(s) for s in val) or "--"
            else:
                cell = md(re.sub(r",?\s*<br>", "; ", val))
            out.append(esc(label) + " & " + cell + r" \\ \midrule")
        out[-1] = out[-1].replace(r"\midrule", r"\bottomrule")
        out.append(r"\end{tabularx}" + "\n")
    return "\n".join(out)


# ---------------------------------------------------------------- traceability

def traceability():
    text = (REQ / "traceability/traceability-matrix.md").read_text()
    rows = [c for c in table_rows(text) if c and c[0].startswith(("Req", "**FR", "**NFR", "**Σ"))]
    head = rows[0]
    gi = [i for i, h in enumerate(head) if re.match(r"(G|QG|T)-\d", h)]
    ui = [i for i, h in enumerate(head) if h.startswith("UC-")]
    st = head.index("Stakeholders")
    out = []
    uncovered = []
    for r in rows[1:]:
        rid = r[0].strip("*")
        if rid.startswith("Σ"):
            uncovered = [head[i] for i in gi + ui if r[i].startswith("⚠")]
            continue

        def cells(idx):
            res = []
            for i in idx:
                v = r[i]
                if v == "✓":
                    res.append(head[i])
                elif v == "~":
                    res.append(head[i] + " (partial)")
                elif v.startswith("⚠"):
                    res.append(head[i] + " (conflict)")
            return ", ".join(res) or "none"

        out.append(f"{esc(rid)} & {esc(cells(gi))} & {esc(cells(ui))} & {esc(r[st])} \\\\")
    return "\n".join(out), uncovered


# ---------------------------------------------------------------- model ID tables

def goal_rows():
    text = (REQ / "models/goal-model.md").read_text()
    rows = [c for c in table_rows(text.split("## Goal Model piStar Code")[0])][1:]
    for c in rows:
        assert len(c) >= 3 and c[2], f"goal-model.md: {c[0]} has no actor"
    return "\n".join(f"{esc(c[0])} & {md(c[1])} & {esc(c[2])} \\\\" for c in rows)


def uc_rows():
    text = (REQ / "models/use-case-diagram.md").read_text()
    rows = [c for c in list(table_rows(text.split("## List of use cases")[1]))[1:]]
    half = (len(rows) + 1) // 2
    out = []
    for i in range(half):
        a = rows[i]
        b = rows[i + half] if i + half < len(rows) else ["", ""]
        out.append(f"{esc(a[0])} & {md(a[1])} & {esc(b[0])} & {md(b[1])} \\\\")
    return "\n".join(out)


# ---------------------------------------------------------------- assemble

def main():
    terms, fr = functional()
    qm, constraint, nfrs = nonfunctional()
    trace, uncovered = traceability()
    assert uncovered == [], f"goal/use case without requirement: {uncovered}"

    def group(pred):
        return "\n".join(v["tex"] for k, v in nfrs.items() if pred(v))

    by_char = {}
    for k, v in nfrs.items():
        for name, *_ in qm:
            if name.lower() in v["quality"].lower():
                by_char.setdefault(name, []).append(k)
    qm_rows = "\n".join(
        f"{esc(n)} & {esc(p)} & {esc(sub)} & {', '.join(by_char.get(n, [])) or '--'} & {md(why)} \\\\ \\midrule"
        for n, p, sub, why in qm)
    qm_rows = qm_rows.rsplit(r"\midrule", 1)[0]

    perf = {"NFR-01", "NFR-02", "NFR-03"}
    attributes = []
    order = [n for n, *_ in qm if n not in ("Performance efficiency", "Compatibility")]
    done = set(perf) | {"NFR-16"}
    for n in order:
        ids = [k for k in nfrs if k not in done and nfrs[k]["quality"].lower().startswith(n.lower())]
        if ids:
            attributes.append(r"\subsubsection{" + esc(n) + "}")
            attributes += [nfrs[k]["tex"] for k in ids]
            done |= set(ids)
    missing = set(nfrs) - done
    assert not missing, f"NFRs not placed: {missing}"

    rep = {
        "TERMS": "\n".join(f"{esc(a)} & {md(b)} \\\\" for a, b in terms),
        "FR": fr,
        "NFR_PERF": "\n".join(nfrs[k]["tex"] for k in sorted(perf)),
        "NFR_CONSTRAINT": md(constraint) + "\n\n" + nfrs["NFR-16"]["tex"],
        "QUALITY_MODEL": qm_rows,
        "NFR_ATTRIBUTES": "\n".join(attributes),
        "USE_CASES": use_cases(),
        "TRACE": trace,
        "GOALS": goal_rows(),
        "UCLIST": uc_rows(),
        "GLOSSARY": "\n".join(
            f"{esc(c[0].strip('`'))} & {md(c[1])} \\\\"
            for c in list(table_rows((REQ / 'models/domain-model.md').read_text().split('## Domain Glossary')[1].split('##')[0]))[1:]),
    }
    tex = (HERE / "spec.tex").read_text()
    for k, v in rep.items():
        tex = tex.replace(f"%%{k}%%", v)
    left = re.findall(r"%%[A-Z_]+%%", tex)
    assert not left, left

    BUILD.mkdir(exist_ok=True)
    (BUILD / "requirements-specification.tex").write_text(tex)
    subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
                    "requirements-specification.tex"], cwd=BUILD, check=True,
                   stdout=subprocess.DEVNULL)
    shutil.copy(BUILD / "requirements-specification.pdf", REQ / "requirements-specification.pdf")
    print("written", REQ / "requirements-specification.pdf")


if __name__ == "__main__":
    main()
