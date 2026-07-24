"""Generic public-API introspector for a Python package.

Walks a package's submodules, collects public top-level functions and
public classes (with their own, non-inherited public methods), parses
docstrings (numpydoc/google/rest via docstring_parser), and emits a
Markdown document: one table per submodule with columns
Function | Input | Output | Description.

Usage:
  <venv>/bin/python gen_api_doc.py <package_name> <output.md> [<title>] \
      [--extra-modules mod1,mod2,...] [--skip-modules mod1,mod2,...]
"""
import sys
import re
import inspect
import pkgutil
import importlib
import argparse
import warnings

warnings.filterwarnings("ignore")

SECTION_ALIASES = {
    "parameters": "params",
    "params": "params",
    "args": "params",
    "arguments": "params",
    "returns": "returns",
    "return": "returns",
    "yields": "returns",
    "yield": "returns",
}

# numpydoc-ish: "name : type" or "name: type" or "name (type):"
_PARAM_RE = re.compile(
    r"^(?P<indent>\s*)(?P<name>[\w\*]+)\s*(?::\s*(?P<type1>[^\n]*)|\((?P<type2>[^\)]*)\)\s*:?\s*(?P<rest>.*))?$"
)


def _split_sections(doc):
    lines = doc.splitlines()
    sections = {"summary": []}
    current = "summary"
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        key = stripped.rstrip(":").lower()
        is_header = False
        if key in SECTION_ALIASES:
            if i + 1 < n and re.match(r"^[-=]{3,}\s*$", lines[i + 1].strip()):
                is_header = True
                i += 1
            elif stripped.endswith(":"):
                is_header = True
        if is_header:
            current = SECTION_ALIASES[key]
            sections.setdefault(current, [])
            i += 1
            continue
        sections.setdefault(current, []).append(line)
        i += 1
    return {k: "\n".join(v).strip("\n") for k, v in sections.items()}


def _parse_param_block(text):
    """Parse a numpydoc/Google-ish parameter block into (name, type, desc) tuples."""
    if not text.strip():
        return []
    lines = text.splitlines()
    entries = []
    cur = None
    base_indent = None
    for line in lines:
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        m = re.match(r"^(?P<name>[\w\*]+)\s*:\s*(?P<type>[^\n]*)$", line.strip())
        m2 = re.match(r"^(?P<name>[\w\*]+)\s*\((?P<type>[^\)]*)\)\s*:?\s*(?P<desc>.*)$", line.strip())
        m3 = re.match(r"^(?P<name>[\w\*]+)\s*:\s*$", line.strip())
        is_new_entry = (base_indent is None or indent <= base_indent) and (m or m2)
        if is_new_entry:
            if cur:
                entries.append(cur)
            base_indent = indent
            if m2:
                cur = [m2.group("name"), m2.group("type").strip(), m2.group("desc").strip()]
            else:
                cur = [m.group("name"), m.group("type").strip(), ""]
        elif cur is not None:
            cur[2] = (cur[2] + " " + line.strip()).strip()
        # else: stray text before first recognized param, ignore
    if cur:
        entries.append(cur)
    return [tuple(e) for e in entries]


def _parse_return_block(text):
    if not text.strip():
        return None
    lines = [l for l in text.splitlines() if l.strip()]
    if not lines:
        return None
    first = lines[0].strip()
    rest = " ".join(l.strip() for l in lines[1:])
    m = re.match(r"^([\w\.\[\], ]+?)\s*:\s*(.*)$", first)
    if m and len(m.group(1)) < 40:
        rtype = m.group(1).strip()
        rdesc = (m.group(2).strip() + " " + rest).strip()
        return (rtype, rdesc)
    # no explicit name/type prefix -> treat whole first line as type if short, else as desc
    if len(first.split()) <= 3 and rest:
        return (first, rest)
    return ("", (first + " " + rest).strip())


def safe_import(name):
    try:
        return importlib.import_module(name)
    except Exception as e:
        print(f"  ! failed to import {name}: {e}", file=sys.stderr)
        return None


def iter_submodules(package_name, skip_modules):
    pkg = safe_import(package_name)
    if pkg is None:
        return
    yield package_name, pkg
    if not hasattr(pkg, "__path__"):
        return
    for finder, name, ispkg in pkgutil.walk_packages(pkg.__path__, prefix=package_name + "."):
        if any(name == s or name.startswith(s + ".") for s in skip_modules):
            continue
        mod = safe_import(name)
        if mod is not None:
            yield name, mod


def fmt_signature(obj):
    try:
        return str(inspect.signature(obj))
    except (ValueError, TypeError):
        return "(...)"


def parse_doc(obj):
    raw = inspect.getdoc(obj) or ""
    if not raw:
        return "", [], None
    try:
        sections = _split_sections(raw)
        summary = " ".join(l.strip() for l in sections.get("summary", "").splitlines() if l.strip())
        params = _parse_param_block(sections.get("params", ""))
        ret = _parse_return_block(sections.get("returns", ""))
        if not summary:
            summary = raw.splitlines()[0].strip()
        return summary, params, ret
    except Exception:
        first_line = raw.splitlines()[0].strip()
        return first_line, [], None


def md_escape(s):
    if s is None:
        return ""
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def truncate(s, n=220):
    s = s or ""
    return s if len(s) <= n else s[: n - 1] + "…"


def format_params(params, sig_params):
    if not params:
        # fall back to raw signature params without docs
        names = [p for p in sig_params if p not in ("self", "cls")]
        return ", ".join(names) if names else "*(none)*"
    parts = []
    for name, ptype, desc in params:
        if name in ("self", "cls"):
            continue
        bit = f"**{name}**"
        if ptype:
            bit += f" (*{ptype}*)"
        if desc:
            bit += f": {truncate(desc, 160)}"
        parts.append(bit)
    return "<br>".join(parts) if parts else "*(none)*"


def format_return(ret):
    if not ret:
        return ""
    rtype, rdesc = ret
    bit = f"*{rtype}*" if rtype else ""
    if rdesc:
        bit = f"{bit}: {truncate(rdesc, 160)}" if bit else truncate(rdesc, 160)
    return bit


def collect_functions(mod, package_name):
    """Public top-level functions defined in (not just imported into) mod."""
    out = []
    for name, obj in sorted(vars(mod).items()):
        if name.startswith("_"):
            continue
        if not inspect.isfunction(obj):
            continue
        if not (obj.__module__ or "").startswith(package_name):
            continue
        out.append((name, obj))
    return out


def collect_classes(mod, package_name):
    out = []
    for name, obj in sorted(vars(mod).items()):
        if name.startswith("_"):
            continue
        if not inspect.isclass(obj):
            continue
        if not (obj.__module__ or "").startswith(package_name):
            continue
        if obj.__module__ != mod.__name__:
            # only document a class in the module where it's actually defined
            continue
        out.append((name, obj))
    return out


def collect_own_methods(cls):
    out = []
    for name, obj in sorted(vars(cls).items()):
        if name.startswith("_") and name != "__init__":
            continue
        if isinstance(obj, (staticmethod, classmethod)):
            out.append((name, obj.__func__))
            continue
        if inspect.isfunction(obj):
            out.append((name, obj))
            continue
        # Boost.Python / pybind11 compiled methods aren't plain functions but
        # are still callable, non-class, non-property attributes.
        if callable(obj) and not inspect.isclass(obj) and not isinstance(obj, (property, type)):
            out.append((name, obj))
    return out


_DIGIT_RUN_RE = re.compile(r"\d+")
_MIN_FALLBACK_DOC_LEN = 20


def dedup_key(obj):
    """A key identifying this callable's "shape" for duplicate detection.

    Two callables (methods on different sibling classes, or top-level
    functions in different modules) that produce the same key are treated as
    structurally identical -- same operation, parameterized differently
    (e.g. by dimensionality/domain in a compiled template family) rather
    than independently-designed API.

    Signature-only matching (ignoring the docstring) is only trusted when
    the signature is "rich" -- >=2 real parameters beyond self/cls. A rich,
    specific parameter list is unlikely to coincidentally match across two
    unrelated operations. A trivial signature (0-1 generic params, e.g.
    `trajectories(self)` or `__init__(self, source)`) carries almost no
    discriminating power by itself -- two *different* filter/reader/writer
    classes sharing that shape is common and would otherwise be wrongly
    flagged as duplicates -- so those fall back to comparing the
    (digit-normalized) docstring instead, requiring it be non-trivial and
    to actually match. This also covers compiled Boost.Python/pybind11
    methods, which have no introspectable signature at all: e.g.
    `FeatureVector<1ul>` and `FeatureVector<17ul>` normalize to the same
    doc text and correctly collapse. If neither signal is available or
    informative, return a never-matching unique key rather than risk
    merging two genuinely different, simply undocumented operations.
    """
    try:
        params = inspect.signature(obj).parameters
        non_self = [(n, p) for n, p in params.items() if n not in ("self", "cls")]
        if len(non_self) >= 2:
            parts = tuple(
                f"{n}:{p.kind.name}={'' if p.default is inspect._empty else repr(p.default)}"
                for n, p in non_self
            )
            return ("sig", parts)
    except (ValueError, TypeError):
        pass
    raw = inspect.getdoc(obj) or ""
    normalized = _DIGIT_RUN_RE.sub("#", raw).strip()
    if len(normalized) >= _MIN_FALLBACK_DOC_LEN:
        return ("doc", normalized)
    return ("unique", id(obj))


def _func_record(mod_name, name, obj):
    desc, params, ret = parse_doc(obj)
    try:
        sig_params = list(inspect.signature(obj).parameters)
    except (ValueError, TypeError):
        sig_params = []
    return {
        "module": mod_name,
        "name": name,
        "sig": fmt_signature(obj),
        "key": dedup_key(obj),
        "desc": desc,
        "input_col": format_params(params, sig_params),
        "output_col": format_return(ret),
    }


def _method_record(mobj_name, mobj):
    mdesc, mparams, mret = parse_doc(mobj)
    try:
        sig_params = list(inspect.signature(mobj).parameters)
    except (ValueError, TypeError):
        sig_params = []
    return {
        "name": mobj_name,
        "sig": fmt_signature(mobj),
        "key": dedup_key(mobj),
        "desc": mdesc,
        "input_col": format_params(mparams, sig_params),
        "output_col": format_return(mret),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("package")
    ap.add_argument("output")
    ap.add_argument("title", nargs="?", default=None)
    ap.add_argument("--skip-modules", default="")
    args = ap.parse_args()

    skip_modules = [s for s in args.skip_modules.split(",") if s]
    title = args.title or args.package

    # ---- Pass 1: collect everything (no rendering yet) ----
    func_records = []
    class_records = []
    seen_functions = set()
    seen_classes = set()

    for mod_name, mod in iter_submodules(args.package, skip_modules):
        for name, obj in collect_functions(mod, args.package):
            key = (obj.__module__, obj.__qualname__)
            if key in seen_functions:
                continue
            seen_functions.add(key)
            func_records.append(_func_record(mod_name, name, obj))

        for cname, cls in collect_classes(mod, args.package):
            ckey = (cls.__module__, cls.__qualname__)
            if ckey in seen_classes:
                continue
            seen_classes.add(ckey)
            cdesc, _, _ = parse_doc(cls)
            bases = ", ".join(b.__name__ for b in cls.__bases__ if b is not object)
            methods = collect_own_methods(cls)
            if not methods and not cdesc:
                continue
            class_records.append({
                "module": mod_name,
                "name": cname,
                "qualname": f"{mod_name}.{cname}",
                "desc": cdesc,
                "bases": bases,
                "methods": [_method_record(mn, mo) for mn, mo in methods],
            })

    # ---- Pass 2: dedup ----

    # Top-level functions: exact (name, key, desc) duplicates across modules
    # -- e.g. the same helper copy-pasted into two modules. Requires an
    # exact description match too (stricter than the method/class rule
    # below) since a same-named, same-shaped function in two unrelated
    # modules is more likely a coincidence than intentional duplication.
    func_groups = {}
    for i, f in enumerate(func_records):
        gkey = (f["name"], f["key"], f["desc"])
        func_groups.setdefault(gkey, []).append(i)
    func_dup_of = {}
    for idxs in func_groups.values():
        if len(idxs) > 1:
            for i in idxs[1:]:
                func_dup_of[i] = idxs[0]

    # Classes: full-shape dedup -- classes whose complete method (name, key)
    # set is identical (>=2 methods) are the same operation parameterized
    # differently (e.g. a compiled template instantiated per dimensionality:
    # FeatureVector1..30, rtree_1..30). Collapse the whole group to one
    # rendered class + a note naming the siblings, not one heading each.
    def shape_key(cr):
        pairs = frozenset((m["name"], m["key"]) for m in cr["methods"])
        if len(pairs) < 2 or len(pairs) != len(cr["methods"]):
            return None
        return pairs

    shape_groups = {}
    for i, cr in enumerate(class_records):
        sk = shape_key(cr)
        if sk is not None:
            shape_groups.setdefault(sk, []).append(i)

    class_shape_dup_of = {}
    class_shape_siblings = {}
    for idxs in shape_groups.values():
        if len(idxs) < 2:
            continue
        idxs_sorted = sorted(idxs, key=lambda i: (len(class_records[i]["name"]), class_records[i]["name"]))
        canonical, siblings = idxs_sorted[0], idxs_sorted[1:]
        class_shape_siblings[canonical] = [class_records[i]["qualname"] for i in siblings]
        for i in siblings:
            class_shape_dup_of[i] = canonical

    # Remaining classes: method-level dedup -- an individual method (name,
    # key) repeated across two different (non-shape-collapsed) classes is
    # boilerplate (constructors, to_csv/to_postgis/validate overrides,
    # shared mixin methods) shown once, on the class it first appears on.
    active = [i for i in range(len(class_records)) if i not in class_shape_dup_of]
    method_first_seen = {}
    method_dup_ref = {}
    for i in active:
        for mi, m in enumerate(class_records[i]["methods"]):
            mkey = (m["name"], m["key"])
            if mkey in method_first_seen:
                first_i = method_first_seen[mkey]
                if first_i != i:
                    method_dup_ref[(i, mi)] = class_records[first_i]["qualname"]
            else:
                method_first_seen[mkey] = i

    # ---- Pass 3: render ----
    lines = []
    lines.append(f"# {title}: API Coverage\n")
    lines.append(
        "Auto-generated from the installed package via introspection "
        "(function signatures + parsed docstrings). Only public, "
        "library-defined functions/classes are listed (inherited "
        "pandas/GeoDataFrame/etc. methods are excluded unless overridden). "
        "Structurally identical duplicates -- the same method name+signature "
        "repeated across sibling classes (boilerplate overrides, or a "
        "compiled template instantiated once per dimensionality/domain), "
        "or the same helper function copy-pasted into multiple modules -- "
        "are shown once, with the other locations named in a note, rather "
        "than repeated in full.\n"
    )

    n_functions = n_classes = n_methods = 0
    n_functions_deduped = n_classes_deduped = n_methods_deduped = 0

    module_order = []
    seen_mod = set()
    for r in func_records + class_records:
        if r["module"] not in seen_mod:
            seen_mod.add(r["module"])
            module_order.append(r["module"])

    for mod_name in module_order:
        section_lines = []

        mod_funcs = [(i, f) for i, f in enumerate(func_records) if f["module"] == mod_name]
        rendered_funcs = [(i, f) for i, f in mod_funcs if i not in func_dup_of]
        if rendered_funcs:
            section_lines.append(f"### `{mod_name}` — functions\n")
            section_lines.append("| Function | Input | Output | Description |")
            section_lines.append("|---|---|---|---|")
            for i, f in rendered_funcs:
                gkey = (f["name"], f["key"], f["desc"])
                dup_mods = sorted({func_records[j]["module"] for j in func_groups[gkey] if j != i})
                note = f"<br>*(identical helper also defined in: {', '.join(dup_mods)})*" if dup_mods else ""
                section_lines.append(
                    f"| `{f['name']}{f['sig']}` | {f['input_col']} | {f['output_col']} | "
                    f"{md_escape(truncate(f['desc'], 200))}{note} |"
                )
                n_functions += 1
                n_functions_deduped += len(dup_mods)

        for i, cr in [(i, cr) for i, cr in enumerate(class_records) if cr["module"] == mod_name]:
            if i in class_shape_dup_of:
                n_classes_deduped += 1
                continue
            section_lines.append(
                f"\n### `{cr['qualname']}`" + (f" (extends `{cr['bases']}`)" if cr["bases"] else "") + "\n"
            )
            if cr["desc"]:
                section_lines.append(f"{md_escape(truncate(cr['desc'], 300))}\n")
            n_classes += 1

            rendered_methods, omitted = [], []
            for mi, m in enumerate(cr["methods"]):
                ref = method_dup_ref.get((i, mi))
                if ref:
                    omitted.append((m["name"], ref))
                    n_methods_deduped += 1
                else:
                    rendered_methods.append(m)

            if rendered_methods:
                section_lines.append("| Method | Input | Output | Description |")
                section_lines.append("|---|---|---|---|")
                for m in rendered_methods:
                    section_lines.append(
                        f"| `{m['name']}{m['sig']}` | {m['input_col']} | {m['output_col']} | "
                        f"{md_escape(truncate(m['desc'], 200))} |"
                    )
                    n_methods += 1
            if omitted:
                refs = sorted({ref for _, ref in omitted})
                names = ", ".join(f"`{n}`" for n, _ in omitted)
                section_lines.append(
                    f"\n*Also has (same name/signature as on `{'`, `'.join(refs)}`): {names}.*\n"
                )

            siblings = class_shape_siblings.get(i)
            if siblings:
                shown = siblings[:8]
                more = f", and {len(siblings) - 8} more" if len(siblings) > 8 else ""
                plural = "s" if len(siblings) != 1 else ""
                section_lines.append(
                    f"\n*Structurally identical to the class above (same method names/signatures) "
                    f"and not shown separately -- {len(siblings)} more variant{plural}: "
                    f"{', '.join('`' + s + '`' for s in shown)}{more}.*\n"
                )

        if section_lines:
            lines.append(f"\n## Module `{mod_name}`\n")
            lines.extend(section_lines)

    lines.append(
        f"\n---\n*Coverage: {n_functions} functions, {n_classes} classes, "
        f"{n_methods} methods documented ({n_functions_deduped} duplicate "
        f"function definitions, {n_classes_deduped} structurally-identical "
        f"duplicate classes, and {n_methods_deduped} duplicate method "
        f"definitions collapsed into the entries above).*\n"
    )

    with open(args.output, "w") as f:
        f.write("\n".join(lines))

    print(
        f"Wrote {args.output}: {n_functions} functions, {n_classes} classes, {n_methods} methods "
        f"(+{n_functions_deduped} dup functions, +{n_classes_deduped} dup classes, "
        f"+{n_methods_deduped} dup methods collapsed)"
    )


if __name__ == "__main__":
    main()
