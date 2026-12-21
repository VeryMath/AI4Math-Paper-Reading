import argparse
import json
from pathlib import Path
import re


def search(query, indices):
    terms = set(query.casefold().split())
    if not terms:
        raise ValueError("Empty query")
    hits = []
    for path in indices:
        doc = json.loads(path.read_text(encoding="utf-8"))
        root = path.resolve().parent
        source = (root / doc["paper"]["source_file"]).resolve()
        if not source.is_relative_to(root):
            raise ValueError("Source must be inside the index directory")
        lines = source.read_text(encoding="utf-8").splitlines()
        for entity in doc["entities"]:
            label, statement = entity["label"], entity["statement"]
            haystack = (label + " " + statement).casefold()
            if not all(term in haystack for term in terms):
                continue
            span = entity["location"]["source_lines"]
            match = re.fullmatch(r"(\d+)(?:[–-](\d+))?", str(span))
            if not match:
                raise ValueError(f"Missing source range for {label}")
            lo, hi = int(match[1]), int(match[2] or match[1])
            if not 1 <= lo <= hi <= len(lines):
                raise ValueError(f"Out-of-range citation for {label}")
            excerpt = "\n".join(lines[lo-1:hi])
            normalized = " ".join(statement.split())
            hits.append(dict(label=label, source=str(source), lines=span,
                             excerpt=excerpt, statement=statement,
                             text_matches=bool(normalized) and normalized in " ".join(excerpt.split()),
                             label_hits=sum(term in label.casefold() for term in terms),
                             dependencies=entity["dependencies"], applicability="unchecked"))
    return sorted(hits, key=lambda h: (-h["label_hits"], h["source"], h["label"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("indices", nargs="+", type=Path)
    args = parser.parse_args()
    print(json.dumps(search(args.query, args.indices), ensure_ascii=False, indent=2))
