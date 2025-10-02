# Contributing
- Do PR changes to `ontology/construction.yaml`.
- **Regenerate the schema automatically before creating a PR:**
  ```bash
  python scripts/generate_schema.py ontology/construction.yaml db/schema.sql
  ```
- Run the validator and Mermaid export locally before creating a PR:
  ```bash
  python validators/validate_ontology.py ontology/construction.yaml
  python scripts/export_mermaid.py ontology/construction.yaml docs/construction.mmd
  ```
