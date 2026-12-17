#!/usr/bin/env python3
"""Deterministic validator for FR tickets (stdlib only).

Usage:
  python scripts/validate_fr.py runs/<run>            # validate every fr/*.md
  python scripts/validate_fr.py runs/<run> --all      # + cross-ticket checks (dup IDs, backlog coverage, dependency cycles)
  python scripts/validate_fr.py path/to/FR-001.md     # validate one file
  python scripts/validate_fr.py --hook                # Claude Code PostToolUse hook (reads JSON on stdin)

Khi có runs/<run>/backlog.yaml, ticket còn được so với backlog: tập BR (không thừa/thiếu), nội dung BR
nguyên văn, front matter `sources`, dòng "Phụ thuộc" ở section 10 (phải đúng depends_on). Mã BR chỉ được tính
là đã kiểm thử khi nằm trên dòng Scenario/tag, không tính dòng ghi chú.

Exit code: 0 ok, 1 errors (CLI), 2 errors (hook -> feedback goes to Claude).
"""
import json
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

REQUIRED_FRONT = ["id", "title", "epic", "priority", "status", "sources"]
SECTIONS = [
    "1. Context & User Story",
    "2. Preconditions & Postconditions",
    "3. Main Flow",
    "4. Alternative & Exception Flows",
    "5. Business Rules",
    "6. Data & Validation",
    "7. Permissions & Audit",
    "8. Acceptance Criteria",
    "9. NFR",
    "10. Dependencies & Out of Scope",
    "11. Assumptions & Open Questions",
    "12. Traceability",
]
PRIORITIES = {"Must", "Should", "Could", "Wont"}
STATUSES = {"draft", "reviewed", "approved", "deprecated"}
VAGUE = [
    "nhanh chóng", "thân thiện", "dễ dàng", "linh hoạt", "phù hợp", "hợp lý",
    "tối ưu", "etc.", "v.v", "and/or", "user-friendly", "fast", "quickly",
    "as soon as possible", "càng sớm càng tốt",
]
TECH_LEAK = re.compile(r"\b(SELECT\s|INSERT\s|UPDATE\s.+SET|table\s+`?\w+`?|REST API|endpoint|microservice|kubernetes|redis|kafka)\b", re.I)
ID_RE = re.compile(r"^FR-\d{3,}$")


def parse_front(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, text[m.end():]


def check_sources_used(fm, body, name):
    """V5: mã S-/A- nhắc trong thân ticket phải nằm trong `sources` của front matter."""
    ids = lambda x: set(re.findall(r"\b[SA]-\d{3,}\b", x))
    declared = ids(fm.get("sources", ""))
    used = ids(body)
    extra = sorted(used - declared)
    if extra:
        return [f"{name}: thân ticket nhắc nguồn không có trong front matter `sources`: {', '.join(extra)} (thêm vào sources và mục 12, hoặc bỏ trích)"]
    return []


def split_sections(body):
    parts = re.split(r"^##\s+(.+?)\s*$", body, flags=re.M)
    out = {}
    for i in range(1, len(parts), 2):
        out[parts[i].strip()] = parts[i + 1]
    return out


def validate_text(text, name):
    errs = []
    fm, body = parse_front(text)
    if fm is None:
        return [f"{name}: thiếu front matter (--- ... ---)"], None
    for k in REQUIRED_FRONT:
        if not fm.get(k):
            errs.append(f"{name}: front matter thiếu/rỗng trường '{k}'")
    if fm.get("id") and not ID_RE.match(fm["id"]):
        errs.append(f"{name}: id '{fm['id']}' sai định dạng (FR-001)")
    if fm.get("id") and Path(name).stem != fm["id"]:
        errs.append(f"{name}: tên file phải trùng id '{fm['id']}'")
    if fm.get("priority") and fm["priority"] not in PRIORITIES:
        errs.append(f"{name}: priority phải thuộc {sorted(PRIORITIES)}")
    if fm.get("status") and fm["status"] not in STATUSES:
        errs.append(f"{name}: status phải thuộc {sorted(STATUSES)}")

    secs = split_sections(body)
    for s in SECTIONS:
        if s not in secs:
            errs.append(f"{name}: thiếu section '## {s}'")
        elif len(re.sub(r"\s+", "", secs[s])) < 15:
            errs.append(f"{name}: section '{s}' quá ngắn/rỗng (ghi 'N/A - lý do' nếu không áp dụng)")

    # Business rules
    br = secs.get("5. Business Rules", "")
    # chỉ tính rule được ĐỊNH NGHĨA ở đầu dòng ("- **BR-001:**"), không tính mã nhắc trong lời rule khác
    br_ids = set(re.findall(r"(?m)^\s*(?:[-*]\s*)?\**\s*(BR-\d{3,})\b", br))
    if "N/A" not in br and not br_ids:
        errs.append(f"{name}: section 5 không có BR-xxx nào")

    # Acceptance criteria / Gherkin
    ac = secs.get("8. Acceptance Criteria", "")
    scenarios = re.split(r"(?m)^\s*(?=(?:@\w+\s+)*Scenario)", ac)
    scenarios = [s for s in scenarios if re.search(r"Scenario", s)]
    if len(scenarios) < 3:
        errs.append(f"{name}: cần ≥ 3 Scenario trong section 8 (hiện {len(scenarios)})")
    for i, sc in enumerate(scenarios, 1):
        for kw in ("Given", "When", "Then"):
            if not re.search(rf"^\s*{kw}\b", sc, re.M):
                errs.append(f"{name}: Scenario #{i} thiếu '{kw}'")
    tags = set(re.findall(r"@(\w+)", ac))
    is_nfr = bool(fm and str(fm.get("title", "")).strip().strip('"').startswith("NFR"))
    for need in (("happy", "exception") if is_nfr else ("happy", "alternative", "exception")):
        if need not in tags:
            errs.append(f"{name}: section 8 thiếu scenario gắn thẻ @{need}")
    # mã BR chỉ được tính khi nằm trên dòng Scenario/tag (không tính dòng ghi chú)
    scenario_lines = "\n".join(
        l for l in ac.splitlines()
        if re.match(r"^\s*(?:@\S+\s+)*Scenario(?: Outline)?\s*:", l) or re.match(r"^\s*@\w", l))
    # each BR should be mentioned in AC
    for b in sorted(br_ids):
        if b not in scenario_lines:
            errs.append(f"{name}: {b} chưa được tham chiếu trong scenario nào (ghi '# {b}' trong Scenario)")

    # Traceability
    tr = secs.get("12. Traceability", "")
    if not re.search(r"\bS-\d{3,}\b|\bA-\d{3,}\b", tr):
        errs.append(f"{name}: section 12 không có nguồn S-xxx/A-xxx")
    for sid in re.findall(r"\bS-\d{3,}\b", fm.get("sources", "")):
        pass

    # Assumptions: tag in text must appear in section 11
    assumed_total = len(re.findall(r"\[ASSUMPTION\]", body))
    assumed_in_11 = len(re.findall(r"\[ASSUMPTION\]", secs.get("11. Assumptions & Open Questions", "")))
    if assumed_total and not assumed_in_11:
        errs.append(f"{name}: có [ASSUMPTION] nhưng section 11 không liệt kê")

    # Vague words / tech leak / placeholders
    # Không quét từ mơ hồ trong chuỗi UI trong ngoặc kép và trong dòng BR (chép nguyên văn từ backlog đã duyệt;
    # nếu BR mơ hồ thì là lỗi của backlog, không phải của ticket).
    scan = re.sub(r'"[^"\n]*"|“[^”\n]*”', " ", body)
    scan = re.sub(r"(?m)^\s*(?:[-*]\s*)?\**\s*BR-\d{3,}\b.*$", " ", scan)
    low = scan.lower()
    for w in VAGUE:
        if w in low:
            errs.append(f"{name}: từ mơ hồ '{w}' - thay bằng số đo hoặc đưa vào Open Questions")
    if re.search(r"\b(TBD|TODO|XXX|lorem)\b", body):
        errs.append(f"{name}: còn placeholder TBD/TODO")
    m = TECH_LEAK.search(body)
    if m:
        errs.append(f"{name}: lẫn giải pháp kỹ thuật ('{m.group(0)}') - yêu cầu chỉ mô tả hành vi")
    if fm:
        errs += check_sources_used(fm, body, name)
    return errs, fm


def load_backlog_ids(run):
    p = run / "backlog.yaml"
    if not p.exists():
        return None, {}
    txt = p.read_text(encoding="utf-8")
    ids = re.findall(r"^\s*-\s*id:\s*(FR-\d+)", txt, re.M)
    deps = {}
    for block in re.split(r"(?m)^\s*-\s*id:\s*", txt)[1:]:
        fid = block.split()[0]
        m = re.search(r"depends_on:\s*\[(.*?)\]", block)
        if fid.startswith("FR-") and m:
            deps[fid] = [d.strip() for d in m.group(1).split(",") if d.strip()]
    return ids, deps


def backlog_registry(run):
    """(defined BR ids, deprecated FR ids) from backlog.yaml. BR set is None if no registry."""
    p = run / "backlog.yaml"
    if not p.exists():
        return None, set()
    txt = p.read_text(encoding="utf-8")
    brs = None
    m = re.search(r"(?m)^business_rules:[ \t]*\n((?:[ \t#-].*\n?|\n)*)", txt)
    if m:
        brs = set(re.findall(r"(?m)^\s*-\s*id:\s*(BR-\d+)", m.group(1)))
    dep = set()
    for block in re.split(r"(?m)^\s*-\s*id:\s*", txt)[1:]:
        if block.startswith("FR-") and re.search(r"(?m)^\s*status:\s*deprecated", block):
            dep.add(block.split()[0])
    return brs, dep


def unknown_br(text, name, run):
    brs, _ = backlog_registry(run)
    if brs is None:
        return []
    return [f"{name}: {b} không có trong business_rules của backlog.yaml (không tự đặt mã BR)"
            for b in sorted(set(re.findall(r"BR-\d{3,}", text)) - brs)]


def _unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
        if "\\\"" in v:
            v = v.replace("\\\"", '"')
    return v


def _norm(t):
    return re.sub(r"\s+", " ", re.sub(r"['\"“”‘’]", "\"", t.replace("**", "").replace("`", ""))).strip()


def parse_backlog(run):
    """{'frs': {id: {rules, depends_on, sources, status}}, 'brs': {id: text}} hoặc None."""
    p = run / "backlog.yaml"
    if not p.exists():
        return None
    txt = p.read_text(encoding="utf-8")
    frs, brs = {}, {}
    for block in re.split(r"(?m)^\s*-\s*id:\s*", txt)[1:]:
        bid = block.split()[0]
        if bid.startswith("FR-"):
            def lst(k):
                m = re.search(rf"(?m)^\s*{k}:\s*\[(.*?)\]", block)
                return None if not m else [x.strip() for x in m.group(1).split(",") if x.strip()]
            st = re.search(r"(?m)^\s*status:\s*(\w+)", block)
            frs[bid] = {"rules": lst("rules"), "depends_on": lst("depends_on"),
                        "sources": lst("sources"), "status": st.group(1) if st else ""}
        elif bid.startswith("BR-"):
            m = re.search(r"(?m)^\s*text:\s*(.+?)\s*$", block)
            if m:
                brs[bid] = _unquote(m.group(1))
    return {"frs": frs, "brs": brs}


def check_backlog(text, name, run):
    """So ticket với backlog.yaml: BR/nguồn/phụ thuộc phải khớp, BR chép nguyên văn."""
    bl = parse_backlog(run)
    fm, body = parse_front(text)
    if not bl or not fm or fm.get("id") not in bl["frs"]:
        return []
    errs = []
    me = bl["frs"][fm["id"]]
    secs = split_sections(body)
    br5 = secs.get("5. Business Rules", "")
    defs = list(re.finditer(r"(?m)^\s*(?:[-*]\s*)?\**\s*(BR-\d{3,})\b", br5))
    ticket_rules = {m.group(1) for m in defs}
    if me["rules"] is not None:
        extra, missing = sorted(ticket_rules - set(me["rules"])), sorted(set(me["rules"]) - ticket_rules)
        if extra:
            errs.append(f"{name}: section 5 có BR không thuộc rules của backlog: {', '.join(extra)}")
        if missing:
            errs.append(f"{name}: section 5 thiếu BR của backlog: {', '.join(missing)}")
    # V3: nội dung BR nguyên văn
    for i, m in enumerate(defs):
        end = defs[i + 1].start() if i + 1 < len(defs) else len(br5)
        seg = _norm(br5[m.end():end])
        want = bl["brs"].get(m.group(1))
        if want and _norm(want) not in seg:
            errs.append(f"{name}: nội dung {m.group(1)} không khớp nguyên văn backlog (không được sửa chữ của rule)")
    # V3: nguồn
    ids = lambda x: set(re.findall(r"\b[SA]-\d{3,}\b", x))
    fsrc = ids(fm.get("sources", ""))
    if me["sources"] is not None and fsrc != set(me["sources"]):
        errs.append(f"{name}: sources ở front matter khác backlog (thừa: {sorted(fsrc - set(me['sources']))}, thiếu: {sorted(set(me['sources']) - fsrc)})")
    miss12 = sorted(fsrc - ids(secs.get("12. Traceability", "")))
    if miss12:
        errs.append(f"{name}: section 12 thiếu nguồn có ở front matter: {', '.join(miss12)}")
    # V4: phụ thuộc
    if me["depends_on"] is not None:
        lines = secs.get("10. Dependencies & Out of Scope", "").splitlines()
        i = next((k for k, l in enumerate(lines) if re.search(r"(?i)phụ thuộc", l)), None)
        if i is None:
            if me["depends_on"]:
                errs.append(f"{name}: section 10 không có mục Phụ thuộc trong khi backlog có depends_on {me['depends_on']}")
        else:
            # chỉ xét đúng dòng "Phụ thuộc" (đến dòng gạch đầu dòng kế tiếp); FR liên quan phải để dòng khác
            j = next((k for k in range(i + 1, len(lines)) if re.match(r"^\s*[-*]\s", lines[k])), len(lines))
            got = set(re.findall(r"FR-\d{3,}", "\n".join(lines[i:j]))) - {fm["id"]}
            want = set(me["depends_on"])
            if got != want:
                errs.append(f"{name}: dòng 'Phụ thuộc' ở section 10 phải liệt kê đúng depends_on của backlog (thừa: {sorted(got - want)}, thiếu: {sorted(want - got)}); FR chỉ liên quan thì ghi ở dòng 'Liên quan' riêng")
    return errs


def find_cycle(deps):
    state = {}

    def dfs(n, path):
        state[n] = 1
        for d in deps.get(n, []):
            if state.get(d) == 1:
                return path + [n, d]
            if d not in state:
                r = dfs(d, path + [n])
                if r:
                    return r
        state[n] = 2
        return None

    for n in list(deps):
        if n not in state:
            r = dfs(n, [])
            if r:
                return r
    return None


def check_model(run):
    """Truy vết của model.yaml: mọi mục có src (trừ kind: assumption), mã S tồn tại trong sources.md, ID không trùng."""
    run = Path(run)
    mp, sp = run / "model.yaml", run / "sources.md"
    if not mp.exists():  # cho phép tên có hậu tố, ví dụ mau/model-mau.yaml
        mp = next(iter(sorted(run.glob("model*.yaml"))), mp)
    if not sp.exists():
        sp = next(iter(sorted(run.glob("sources*.md"))), sp)
    if not mp.exists() or not sp.exists():
        return [f"{run}: cần có cả model.yaml và sources.md"]
    model = re.sub(r"(?m)\s+#.*$", "", mp.read_text(encoding="utf-8"))
    defined = set(re.findall(r"(?m)^\|\s*(S-\d{3,})\s*\|", sp.read_text(encoding="utf-8")))
    errs, seen = [], {}
    blocks = re.split(r"(?m)^\s*- id:\s*", model)[1:]
    for b in blocks:
        ident = b.split("\n")[0].strip().strip('"')
        if ident in seen:
            errs.append(f"model.yaml: ID trùng {ident}")
        seen[ident] = True
        is_conflict = ident.startswith("CF-")
        has_src = re.search(r"\bsrc\s*:", b) or re.search(r"\ba\s*:\s*S-", b)
        empty = re.search(r"\bsrc\s*:\s*\[\s*\]", b)
        assumed = re.search(r"kind\s*:\s*assumption", b)
        if not has_src and not is_conflict:
            errs.append(f"model.yaml: {ident} không có src")
        elif empty and not assumed:
            errs.append(f"model.yaml: {ident} có src rỗng nhưng không phải kind: assumption")
        if assumed and not re.search(r"confidence\s*:", b):
            errs.append(f"model.yaml: {ident} là assumption nhưng thiếu confidence")
    for sid in sorted(set(re.findall(r"\bS-\d{3,}\b", model)) - defined):
        errs.append(f"model.yaml: trích {sid} không có trong sources.md")
    return errs


def validate_run(run, cross):
    errs = []
    files = sorted((run / "fr").glob("FR-*.md"))
    if not files:
        return [f"{run}: chưa có file nào trong fr/"]
    seen = {}
    for f in files:
        text = f.read_text(encoding="utf-8")
        e, fm = validate_text(text, f.name)
        errs += e + unknown_br(text, f.name, run) + check_backlog(text, f.name, run)
        if fm and fm.get("id"):
            if fm["id"] in seen:
                errs.append(f"ID trùng: {fm['id']} ở {f.name} và {seen[fm['id']]}")
            seen[fm["id"]] = f.name
    if cross:
        bl, deps = load_backlog_ids(run)
        if bl is not None:
            deprecated = backlog_registry(run)[1]
            for fid in bl:
                if fid not in seen and fid not in deprecated:
                    errs.append(f"Backlog có {fid} nhưng chưa có file fr/{fid}.md")
            for fid in seen:
                if fid not in bl:
                    errs.append(f"{fid} có file nhưng không nằm trong backlog.yaml")
            cyc = find_cycle(deps)
            if cyc:
                errs.append("Phụ thuộc vòng: " + " -> ".join(cyc))
    return errs


def main():
    args = sys.argv[1:]
    if "--hook" in args:
        try:
            data = json.load(sys.stdin)
            fp = (data.get("tool_input") or {}).get("file_path", "")
        except Exception:
            return 0
        p = Path(fp)
        if not (p.name.startswith("FR-") and p.suffix == ".md" and p.parent.name == "fr" and "runs" in p.parts):
            return 0
        if not p.exists():
            return 0
        text = p.read_text(encoding="utf-8")
        errs, _ = validate_text(text, p.name)
        errs += unknown_br(text, p.name, p.parent.parent) + check_backlog(text, p.name, p.parent.parent)
        if errs:
            print("Validator FR phát hiện lỗi, hãy sửa:\n- " + "\n- ".join(errs), file=sys.stderr)
            return 2
        return 0

    if "--model" in args:
        errs = []
        for a in [x for x in args if not x.startswith("--")]:
            errs += check_model(a)
        if errs:
            print(f"FAIL — {len(errs)} lỗi:")
            for e in errs:
                print(" -", e)
            return 1
        print("OK — model.yaml truy vết được về sources.md.")
        return 0

    cross = "--all" in args
    paths = [a for a in args if not a.startswith("--")]
    if not paths:
        print(__doc__)
        return 1
    errs = []
    for a in paths:
        p = Path(a)
        if p.is_dir():
            errs += validate_run(p, cross)
        else:
            text = p.read_text(encoding="utf-8")
            e, _ = validate_text(text, p.name)
            errs += e
            if p.parent.name == "fr":
                errs += unknown_br(text, p.name, p.parent.parent) + check_backlog(text, p.name, p.parent.parent)
    if errs:
        print(f"FAIL — {len(errs)} lỗi:")
        for e in errs:
            print(" -", e)
        return 1
    print("OK — tất cả ticket đạt kiểm tra tất định.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
