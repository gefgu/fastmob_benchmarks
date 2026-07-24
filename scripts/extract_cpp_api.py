"""Best-effort structural extractor for MoveTK's header-only C++ API.

C++ templates have no runtime reflection, so unlike the Python generator
this just regex-scans each header for top-level `template<...> class/struct
Name` declarations (capturing template params) and, where present, the
public `operator()` signature (the usual entry point for MoveTK's
functor-style algorithms). Output: one markdown table per header file.
"""
import re
import sys
from pathlib import Path

# Headers that are entirely SFINAE/type-trait plumbing (compile-time
# metaprogramming helpers), not public algorithmic API -- excluded outright
# rather than listed as if they were user-facing classes.
INTERNAL_HEADERS = {"utils/Meta.h", "utils/Requirements.h", "utils/TypeChecks.h", "ds/Traits.h"}

# Outside those headers, the same kind of internal helper is still
# identifiable by convention: C++'s own idiom for "implementation detail,
# not public API" is a `detail` namespace, and MoveTK's own trait-detector
# structs follow an `is_<noun>` naming convention (e.g. `is_tuple`,
# `is_L2_norm`). Filter both rather than hardcoding every occurrence.
IS_TRAIT_NAME_RE = re.compile(r"^is_[a-z0-9_]+$")


def is_internal_plumbing(rel_path, namespace, name):
    if rel_path in INTERNAL_HEADERS:
        return True
    if "detail" in namespace.split("::"):
        return True
    if IS_TRAIT_NAME_RE.match(name):
        return True
    return False


TEMPLATE_CLASS_RE = re.compile(
    r"template\s*<([^;{]*?)>\s*\n?\s*(class|struct)\s+(\w+)", re.MULTILINE | re.DOTALL
)
PLAIN_CLASS_RE = re.compile(r"^\s*(class|struct)\s+(\w+)\s*[:{]", re.MULTILINE)
NAMESPACE_RE = re.compile(r"namespace\s+([\w:]+)\s*\{")
OPERATOR_CALL_RE = re.compile(
    r"(?:template\s*<[^;{]*?>\s*)?\n?\s*[\w:<>,\s\*&]+?\boperator\(\)\s*\(([^;{]*)\)\s*(?:const\s*)?\{",
    re.MULTILINE | re.DOTALL,
)
FREE_FUNCTION_RE = re.compile(
    r"^\s*(?:template\s*<[^;{]*?>\s*\n?\s*)?[\w:<>,\s\*&]+\s+(\w+)\s*\(([^;{]*)\)\s*(?:const\s*)?\{",
    re.MULTILINE | re.DOTALL,
)


def find_namespace(text, pos):
    ns = None
    for m in NAMESPACE_RE.finditer(text, 0, pos):
        ns = m.group(1)
    return ns or ""


def clean_ws(s):
    return re.sub(r"\s+", " ", s).strip()


BRIEF_RE = re.compile(r"@brief\s+(.*?)(?:\n\s*\*/|\n\s*\*\s*\n|\n[^\*])", re.DOTALL)


def find_preceding_brief(text, pos, lookback=800):
    chunk = text[max(0, pos - lookback): pos]
    matches = list(BRIEF_RE.finditer(chunk))
    if not matches:
        return None
    return clean_ws(matches[-1].group(1))


def extract_file(path):
    text = path.read_text(errors="ignore")
    classes = []
    for m in TEMPLATE_CLASS_RE.finditer(text):
        tparams, kind, name = m.groups()
        ns = find_namespace(text, m.start())
        brief = find_preceding_brief(text, m.start())
        # look for operator() within the next ~4000 chars (this class's body, roughly)
        window = text[m.end(): m.end() + 6000]
        op_m = OPERATOR_CALL_RE.search(window)
        call_sig = clean_ws(op_m.group(1)) if op_m else None
        classes.append(
            {
                "namespace": ns,
                "kind": kind,
                "name": name,
                "template_params": clean_ws(tparams),
                "call_operator": call_sig,
                "brief": brief,
            }
        )
    # dedupe by name (regex can double-match forward decls)
    seen = set()
    out = []
    for c in classes:
        key = (c["namespace"], c["name"])
        if key in seen:
            continue
        seen.add(key)
        out.append(c)
    return out


def md_escape(s):
    if not s:
        return ""
    return s.replace("|", "\\|").replace("\n", " ").strip()


def main():
    root = Path(sys.argv[1])
    files = sorted(root.rglob("*.h"))
    total = 0
    skipped_internal = 0
    for f in files:
        rel = f.relative_to(root.parent.parent)  # movetk/... relative path
        header_key = f.relative_to(root).as_posix()  # e.g. "utils/Meta.h"
        all_classes = extract_file(f)
        classes = [c for c in all_classes if not is_internal_plumbing(header_key, c["namespace"], c["name"])]
        skipped_internal += len(all_classes) - len(classes)
        if not classes:
            continue
        print(f"\n### `{rel}`\n")
        print("| Class | Template parameters | `operator()` / call signature | Description |")
        print("|---|---|---|---|")
        for c in classes:
            full = f"{c['namespace']}::{c['name']}" if c["namespace"] else c["name"]
            tp = md_escape(c["template_params"])[:180]
            call = f"({md_escape(c['call_operator'])[:200]})" if c["call_operator"] else ""
            desc = md_escape(c["brief"])[:220] if c["brief"] else ""
            print(f"| `{full}` ({c['kind']}) | `{tp}` | `{call}` | {desc} |")
            total += 1
    print(
        f"\n<!-- total classes/structs extracted: {total} "
        f"({skipped_internal} internal SFINAE/type-trait plumbing structs excluded) -->",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
