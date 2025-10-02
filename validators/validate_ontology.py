#!/usr/bin/env python3
import sys, json, yaml
ALLOWED_CARD = {"1-1","1-many","many-1","many-many","many-to-many"}
def load(path):
    with open(path, "r", encoding="utf-8") as f:
        if path.endswith(".json"):
            return json.load(f)
        return yaml.safe_load(f)
def main():
    path = sys.argv[1] if len(sys.argv)>1 else "ontology/construction.yaml"
    d = load(path); errs, warns = [], []
    nt = d.get("node_types", []); rt = d.get("relation_types", [])
    nt_names = [n["name"] for n in nt]
    if len(nt_names) != len(set([x.lower() for x in nt_names])):
        errs.append("Duplicate node type names.")
    for rel in rt:
        if rel.get("cardinality") not in ALLOWED_CARD:
            errs.append(f"Relation {rel['name']} has invalid cardinality {rel.get('cardinality')}")
        if rel.get("from_type") not in nt_names:
            errs.append(f"Relation {rel['name']} from_type {rel.get('from_type')} not a node_type")
        if rel.get("to_type") not in nt_names:
            errs.append(f"Relation {rel['name']} to_type {rel.get('to_type')} not a node_type")
    for rel in rt:
        if rel["name"] in {"INSTANCE_OF","LOCATED_IN"} and rel.get("cardinality") != "many-1":
            errs.append(f"{rel['name']} should be many-1")
    if any(r["name"]=="USES_RESOURCE" and r["from_type"]=="Phase" for r in rt):
        errs.append("USES_RESOURCE from Phase disallowed (attach to Task).")
    if errs:
        print("[ERROR] Validation errors:"); [print(' -', e) for e in errs]; sys.exit(1)
    print("[OK] Validation OK")
if __name__ == "__main__": main()
