# Open Construction Ontology (v0.3)

A lightweight and explainable **ontology for the construction industry**.

## Why another ontology?

There are existing efforts such as **DICoN** (Digital Construction Ontologies) and academic models.  
However, in practical projects we found that many existing ontologies are:

- **Too broad or academic** → difficult to apply directly on real sites  
- **Not schedule- or productivity-aware** → limited support for explaining *why* tasks slip  
- **Heavyweight** → complex to implement in databases, causing performance and adoption issues  
- **Hard to integrate** with everyday project data (spreadsheets, site logs, weather, sensors)

The **Open Construction Ontology** is designed with a different emphasis:

- **Anti-bloat**: minimal node and edge types, daily/weekly bucketing rules  
- **Explainable**: every relation supports “why did this delay happen?” style queries  
- **Schedule-aware**: includes tasks, dependencies, delays, resources, weather, risks  
- **Auditable**: clear rules and Postgres schema with integrity constraints  
- **Extensible**: can be iteratively expanded for productivity, quality, and safety use cases

Our aim is to make an ontology that can be **used immediately in practice**, not just in theory.

---

## Features

This repository includes:
- **Ontology definition** in YAML  
- **Validation tools**  
- **Mermaid exporter** for diagrams  
- **Postgres schema** with safety checks  
- **Demo dataset and graph visualization**

---


## 🚀 Quick Start

Validate the ontology and generate a Mermaid diagram:

```bash
pip install pyyaml
python validators/validate_ontology.py ontology/construction.yaml
python scripts/export_mermaid.py ontology/construction.yaml docs/construction.mmd
```

This will:
- Check that the ontology is consistent  
- Export a class diagram into `docs/construction.mmd` (renderable in Markdown or with Mermaid tools)

**Generate updated PostgreSQL schema:**
```bash
python scripts/generate_schema.py ontology/construction.yaml db/schema.sql
```

---

## 🗄️ Database (Postgres)

Set up the database schema:

```bash
psql -f db/schema.sql
```

This creates:
- `node`, `node_attr`, `edge` tables  
- Triggers that enforce allowed node/edge types and prevent invalid relationships

---

## 🧪 Demo Data

A small **seed dataset** is included in the `demo/` folder:

- `seed.yaml` – human-readable ontology instance  
- `seed_nodes.csv` / `seed_edges.csv` – CSVs for import  
- `seed.sql` – SQL inserts for Postgres  
- `graph_demo.py` – Python demo to visualize the graph

---

## 📊 Demo Graph with Python

Install dependencies:

```bash
pip install networkx pyyaml matplotlib
```

Run the demo:

```bash
python demo/graph_demo.py
```

This will:
- Load `demo/seed.yaml`  
- Build a graph with NetworkX  
- Render a simple visualization of nodes and edges  

---

## 📜 License

This project is licensed under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**.  
See the [LICENSE](LICENSE) file for details.
