#!/usr/bin/env python3
import yaml, sys
def to_mermaid(d):
    out = ["%% Mermaid class diagram","classDiagram"]
    for nt in d.get("node_types", []):
        out.append(f"  class {nt['name']} {{")
        for a in nt.get("attributes", []):
            req = "*" if a.get("required") else ""
            out.append(f"    {a['dtype']} {a['name']}{req}")
        out.append("  }")
    for rt in d.get("relation_types", []):
        arrow = "-->" if rt.get("directed", True) else "--"
        label = f' "{rt["name"]}\n{rt["cardinality"]}" '
        out.append(f"  {rt['from_type']} {arrow}{label}{rt['to_type']}")
    return "\n".join(out)
def main(src='ontology/construction.yaml', dst='docs/construction.mmd'):
    d = yaml.safe_load(open(src,'r',encoding='utf-8'))
    m = to_mermaid(d); open(dst,'w',encoding='utf-8').write(m); print('Wrote', dst)
if __name__=='__main__':
    args=sys.argv[1:] or []
    main(args[0] if args else 'ontology/construction.yaml', args[1] if len(args)>1 else 'docs/construction.mmd')
