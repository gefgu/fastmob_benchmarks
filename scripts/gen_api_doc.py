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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("package")
    ap.add_argument("output")
    ap.add_argument("title", nargs="?", default=None)
    ap.add_argument("--skip-modules", default="")
    args = ap.parse_args()

    skip_modules = [s for s in args.skip_modules.split(",") if s]
    title = args.title or args.package

    lines = []
    lines.append(f"# {title}: API Coverage\n")
    lines.append(
        "Auto-generated from the installed package via introspection "
        "(function signatures + parsed docstrings). Only public, "
        "library-defined functions/classes are listed (inherited "
        "pandas/GeoDataFrame/etc. methods are excluded unless overridden).\n"
    )

    n_functions = 0
    n_classes = 0
    n_methods = 0

    seen_functions = set()
    seen_classes = set()

    for mod_name, mod in iter_submodules(args.package, skip_modules):
        section_lines = []

        funcs = collect_functions(mod, args.package)
        funcs = [(n, o) for n, o in funcs if o not in seen_functions or seen_functions.add(o) is None]
        real_funcs = []
        for n, o in funcs:
            key = (o.__module__, o.__qualname__)
            if key in seen_functions:
                continue
            seen_functions.add(key)
            real_funcs.append((n, o))

        if real_funcs:
            section_lines.append(f"### `{mod_name}` — functions\n")
            section_lines.append("| Function | Input | Output | Description |")
            section_lines.append("|---|---|---|---|")
            for name, obj in real_funcs:
                sig = fmt_signature(obj)
                desc, params, ret = parse_doc(obj)
                sig_params = list(inspect.signature(obj).parameters) if True else []
                try:
                    sig_params = list(inspect.signature(obj).parameters)
                except (ValueError, TypeError):
                    sig_params = []
                input_col = format_params(params, sig_params)
                output_col = format_return(ret)
                section_lines.append(
                    f"| `{name}{sig}` | {input_col} | {output_col} | {md_escape(truncate(desc, 200))} |"
                )
                n_functions += 1

        classes = collect_classes(mod, args.package)
        for cname, cls in classes:
            ckey = (cls.__module__, cls.__qualname__)
            if ckey in seen_classes:
                continue
            seen_classes.add(ckey)
            cdesc, _, _ = parse_doc(cls)
            bases = ", ".join(
                b.__name__ for b in cls.__bases__ if b is not object
            )
            methods = collect_own_methods(cls)
            if not methods and not cdesc:
                continue
            section_lines.append(f"\n### `{mod_name}.{cname}`" + (f" (extends `{bases}`)" if bases else "") + "\n")
            if cdesc:
                section_lines.append(f"{md_escape(truncate(cdesc, 300))}\n")
            n_classes += 1
            if methods:
                section_lines.append("| Method | Input | Output | Description |")
                section_lines.append("|---|---|---|---|")
                for mname, mobj in methods:
                    sig = fmt_signature(mobj)
                    mdesc, mparams, mret = parse_doc(mobj)
                    try:
                        sig_params = list(inspect.signature(mobj).parameters)
                    except (ValueError, TypeError):
                        sig_params = []
                    input_col = format_params(mparams, sig_params)
                    output_col = format_return(mret)
                    section_lines.append(
                        f"| `{mname}{sig}` | {input_col} | {output_col} | {md_escape(truncate(mdesc, 200))} |"
                    )
                    n_methods += 1

        if section_lines:
            lines.append(f"\n## Module `{mod_name}`\n")
            lines.extend(section_lines)

    lines.append(
        f"\n---\n*Coverage: {n_functions} functions, {n_classes} classes, "
        f"{n_methods} methods documented.*\n"
    )

    with open(args.output, "w") as f:
        f.write("\n".join(lines))

    print(f"Wrote {args.output}: {n_functions} functions, {n_classes} classes, {n_methods} methods")


if __name__ == "__main__":
    main()
