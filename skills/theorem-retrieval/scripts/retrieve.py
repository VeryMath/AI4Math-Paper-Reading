import argparse
from graphlib import TopologicalSorter
from hashlib import sha256
import json
from pathlib import Path
import re


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON field {key}")
        result[key] = value
    return result


def read_source(root, filename, digest=None):
    relative = Path(filename)
    source = (root / relative).resolve()
    if not source.is_relative_to(root) or (digest is not None and relative.is_absolute()):
        raise ValueError("Source must be inside the index directory")
    data = source.read_bytes()
    actual = sha256(data).hexdigest()
    if digest is not None and digest != actual:
        raise ValueError(f"source digest mismatch for {filename}")
    return source, actual, data.decode("utf-8").splitlines()


def excerpt_at(lines, lo, hi, label):
    if type(lo) is not int or type(hi) is not int or not 1 <= lo <= hi <= len(lines):
        raise ValueError(f"Out-of-range citation for {label}")
    return "\n".join(lines[lo - 1:hi])


def text_field(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected nonempty text")
    return value


def text_list(values, allow_empty=False):
    if not isinstance(values, list) or (not values and not allow_empty):
        raise ValueError("expected a list of strings")
    return [text_field(value) for value in values]


def record_location(root, source, digest, lo, hi):
    return {
        "file": source.relative_to(root).as_posix(),
        "sha256": digest, "start_line": lo, "end_line": hi,
        "locator": f"sha256:{digest}#L{lo}-L{hi}",
    }


def transfer_fields(entry):
    symbols = entry["symbol_map"]
    if not isinstance(symbols, dict) or not symbols:
        raise ValueError("missing symbol map")
    for key, value in symbols.items():
        text_field(key)
        text_field(value)
    return {
        "symbol_map": symbols,
        "parameter_ranges": text_list(entry["parameter_ranges"]),
        "failure_conditions": text_list(entry["failure_conditions"]),
    }


def mapped_entries(doc, root):
    text_field(doc["scope"])
    if not isinstance(doc["records"], list) or not doc["records"]:
        raise ValueError("source map requires records")
    sources = {name: read_source(root, entry["file"], text_field(entry["sha256"]))
               for name, entry in doc["sources"].items()}
    for entry in doc["records"]:
        label = text_field(entry["label"])
        source, digest, lines = sources[entry["source"]]
        lo, hi = entry["start_line"], entry["end_line"]
        excerpt = excerpt_at(lines, lo, hi, label)
        if text_field(entry["anchor"]) not in excerpt:
            raise ValueError(f"source anchor absent from {label}")
        yield {
            "id": text_field(entry["id"]), "label": label,
            "source": record_location(root, source, digest, lo, hi),
            "anchor": entry["anchor"], "excerpt": excerpt,
            "scope": doc["scope"], "source_context": text_field(entry["source_context"]),
            **transfer_fields(entry),
            "direct_dependencies": text_list(entry["direct_dependencies"], allow_empty=True),
            "uncertain_dependencies": text_list(entry.get("uncertain_dependencies", []), allow_empty=True),
            "external_refs": text_list(entry.get("external_refs", []), allow_empty=True),
            "source_check": "hash_and_anchor_match", "applicability": "unchecked",
        }


def indexed_entries(doc, root, notes):
    source, digest, lines = read_source(root, doc["paper"]["source_file"])
    annotations = {}
    if notes is not None:
        if notes["source_sha256"] != digest:
            raise ValueError("notes refer to a different source revision")
        annotations = notes["records"]
        if not isinstance(annotations, dict) or not annotations:
            raise ValueError("provide notes keyed by original labels")
        if set(annotations) - {entity["label"] for entity in doc["entities"]}:
            raise ValueError("unresolved label in transfer notes")
        for annotation in annotations.values():
            if set(annotation) != {"anchor", "symbol_map", "parameter_ranges", "failure_conditions"}:
                raise ValueError("notes may only provide an anchor, symbols, ranges and failure conditions")
    for entity in doc["entities"]:
        label = text_field(entity["label"])
        lo, hi = source_lines(entity)
        excerpt = excerpt_at(lines, lo, hi, label)
        statement = text_field(entity["statement"])
        if " ".join(statement.split()) not in " ".join(excerpt.split()):
            raise ValueError(f"statement does not match the local source for {label}")
        details = {key: entity.get(key) for key in ("symbol_map", "parameter_ranges", "failure_conditions")}
        checked = "local_statement_match"
        if label in annotations:
            note = annotations[label]
            if text_field(note["anchor"]) not in excerpt:
                raise ValueError(f"annotation anchor absent from {label}")
            details = {"anchor": note["anchor"], **transfer_fields(note)}
            checked = "hash_anchor_and_statement_match"
        yield {
            "id": label, "label": label, "source": record_location(root, source, digest, lo, hi),
            "excerpt": excerpt, "statement": statement, "scope": doc.get("merge_status"),
            "source_context": entity.get("source_context"),
            **details,
            "direct_dependencies": text_list(entity["dependencies"], allow_empty=True),
            "uncertain_dependencies": entity.get("uncertain_dependencies", []),
            "external_refs": entity.get("external_refs", []),
            "source_check": checked, "applicability": "unchecked",
        }


def transfer_records(doc, root, query, notes=None):
    terms = set(query.casefold().split())
    if not terms:
        raise ValueError("Empty query")
    if doc.get("format") == "verymath-source-map-v1":
        if notes is not None:
            raise ValueError("shared maps already contain transfer annotations")
        entries = mapped_entries(doc, root)
    else:
        entries = indexed_entries(doc, root, notes)
    table = {}
    for record in entries:
        key = record["id"]
        if key in table:
            raise ValueError(f"duplicate source record {key}")
        table[key] = record
    graph = {key: row["direct_dependencies"] for key, row in table.items()}
    for key, direct in graph.items():
        if len(direct) != len(set(direct)) or set(direct) - table.keys():
            raise ValueError(f"duplicate or unresolved dependency for {key}")
    # 只沿有记录的直接依赖计算可达性，待核查引用与外部文献保留原样。
    closure = {}
    for key in TopologicalSorter(graph).static_order():
        reachable = set(graph[key])
        for parent in graph[key]:
            reachable.update(closure[parent])
        closure[key] = reachable
    hits = []
    for key, row in table.items():
        symbols = row["symbol_map"] or {}
        searchable = " ".join([key, row["label"], row["source"]["locator"],
                               row.get("statement", row["excerpt"]), *symbols, *symbols.values(),
                               *(row["parameter_ranges"] or []), *(row["failure_conditions"] or [])]).casefold()
        if terms != {"*"} and not all(term in searchable for term in terms):
            continue
        row["indirect_dependencies"] = sorted(closure[key] - set(graph[key]))
        row["dependency_locations"] = {name: table[name]["source"] for name in sorted(closure[key])}
        hits.append(row)
    return hits


def source_lines(entity):
    span = entity["location"]["source_lines"]
    match = re.fullmatch(r"(\d+)(?:[–-](\d+))?", str(span))
    if not match:
        raise ValueError(f"Missing source range for {entity['label']}")
    return int(match[1]), int(match[2] or match[1])


def search(query, indices, records=False, notes=None):
    terms = set(query.casefold().split())
    if not terms:
        raise ValueError("Empty query")
    if notes is not None and (not records or len(indices) != 1):
        raise ValueError("use notes with --records and exactly one structure index")
    hits = []
    for path in indices:
        doc = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
        root = path.resolve().parent
        if records:
            hits.extend(transfer_records(doc, root, query, notes))
            continue
        if doc.get("format") == "verymath-source-map-v1":
            raise ValueError("query a shared source map with --records")
        source, _, lines = read_source(root, doc["paper"]["source_file"])
        for entity in doc["entities"]:
            label, statement = entity["label"], entity["statement"]
            haystack = (label + " " + statement).casefold()
            if not all(term in haystack for term in terms):
                continue
            span = entity["location"]["source_lines"]
            lo, hi = source_lines(entity)
            excerpt = excerpt_at(lines, lo, hi, label)
            normalized = " ".join(statement.split())
            hits.append(dict(label=label, source=str(source), lines=span,
                             excerpt=excerpt, statement=statement,
                             text_matches=bool(normalized) and normalized in " ".join(excerpt.split()),
                             label_hits=sum(term in label.casefold() for term in terms),
                             dependencies=entity["dependencies"], applicability="unchecked"))
    if records:
        return sorted(hits, key=lambda h: (h["id"].casefold() != query.casefold(),
                                           h["source"]["locator"], h["id"]))
    return sorted(hits, key=lambda h: (-h["label_hits"], h["source"], h["label"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--records", action="store_true",
                        help="return portable source records with dependency locations, '*' selects all")
    parser.add_argument("--notes", type=Path, help="review notes keyed by a structure index's original labels")
    parser.add_argument("query")
    parser.add_argument("indices", nargs="+", type=Path)
    args = parser.parse_args()
    notes = None
    if args.notes is not None:
        notes = json.loads(args.notes.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    print(json.dumps(search(args.query, args.indices, args.records, notes), ensure_ascii=False, indent=2))
