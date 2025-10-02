# Documentation

This directory contains documentation generated from the Open Construction Ontology.

## Files

- `construction.mmd` - Mermaid class diagram generated from the ontology
- Future documentation files will be added here

## Generating Documentation

To update the Mermaid diagram after ontology changes:

```bash
python scripts/export_mermaid.py ontology/construction.yaml docs/construction.mmd
```
