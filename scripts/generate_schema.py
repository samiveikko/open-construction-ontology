#!/usr/bin/env python3
"""
Schema Generator for Open Construction Ontology
Generates PostgreSQL schema.sql from construction.yaml ontology definition
"""

import sys
import yaml
from typing import List, Dict, Any, Set

def load_ontology(path: str) -> Dict[str, Any]:
    """Load ontology YAML file"""
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def generate_node_check_constraint(node_types: List[Dict[str, Any]]) -> str:
    """Generate CHECK constraint for node types"""
    node_names = [nt["name"] for nt in node_types]
    node_names_str = "','".join(node_names)
    return f"CHECK (type IN ('{node_names_str}'))"

def generate_edge_check_constraint(relation_types: List[Dict[str, Any]]) -> str:
    """Generate CHECK constraint for edge types"""
    edge_names = [rt["name"] for rt in relation_types]
    edge_names_str = "','".join(edge_names)
    return f"CHECK (type IN ('{edge_names_str}'))"

def generate_trigger_function(relation_types: List[Dict[str, Any]]) -> str:
    """Generate trigger function for edge validation"""
    trigger_lines = []
    
    for rt in relation_types:
        from_type = rt["from_type"]
        to_type = rt["to_type"]
        rel_name = rt["name"]
        
        trigger_lines.append(
            f"  IF NEW.type='{rel_name}' AND NOT (src_type='{from_type}' AND dst_type='{to_type}') "
            f"THEN RAISE EXCEPTION '{rel_name} must be {from_type}->{to_type}'; END IF;"
        )
    
    conditions_str = "\n".join(trigger_lines)
    
    return f"""CREATE OR REPLACE FUNCTION check_edge_types() RETURNS trigger AS $$
DECLARE src_type TEXT; dst_type TEXT;
BEGIN
  SELECT type INTO src_type FROM node WHERE id = NEW.src;
  SELECT type INTO dst_type FROM node WHERE id = NEW.dst;
{conditions_str}
  RETURN NEW;
END; $$ LANGUAGE plpgsql;"""

def generate_unique_indexes(relation_types: List[Dict[str, Any]]) -> List[str]:
    """Generate UNIQUE indexes based on cardinality constraints"""
    unique_indexes = []
    
    for rt in relation_types:
        cardinality = rt.get("cardinality", "")
        rel_name = rt["name"]
        
        # Generate unique indexes for many-1 relationships
        if cardinality == "many-1":
            unique_indexes.append(
                f"CREATE UNIQUE INDEX IF NOT EXISTS ux_{rel_name.lower()}"
                f" ON edge (src) WHERE (type='{rel_name}');"
            )
    
    return unique_indexes

def generate_schema(ontology_path: str) -> str:
    """Generate complete PostgreSQL schema from ontology"""
    ontology = load_ontology(ontology_path)
    
    node_types = ontology.get("node_types", [])
    relation_types = ontology.get("relation_types", [])
    
    # Generate main schema
    schema_parts = [
        "-- Generated schema from Open Construction Ontology",
        "-- This file is auto-generated. Do not edit manually.",
        f"-- Generated from: {ontology_path}",
        "",
        "-- Postgres schema with whitelist checks",
        "CREATE TABLE node (",
        "  id BIGSERIAL PRIMARY KEY,",
        f"  type TEXT NOT NULL {generate_node_check_constraint(node_types)},",
        "  label TEXT,",
        "  created_at TIMESTAMPTZ DEFAULT now()",
        ");",
        "",
        "CREATE TABLE node_attr (",
        "  node_id BIGINT REFERENCES node(id) ON DELETE CASCADE,",
        "  name TEXT NOT NULL,",
        "  value TEXT,",
        "  PRIMARY KEY (node_id, name)",
        ");",
        "",
        "CREATE TABLE edge (",
        "  id BIGSERIAL PRIMARY KEY,",
        f"  type TEXT NOT NULL {generate_edge_check_constraint(relation_types)},",
        "  src BIGINT NOT NULL REFERENCES node(id) ON DELETE CASCADE,",
        "  dst BIGINT NOT NULL REFERENCES node(id) ON DELETE CASCADE,",
        "  weight REAL,",
        "  ctx_bucket DATE,",
        "  properties JSONB DEFAULT '{}'::jsonb,",
        "  created_at TIMESTAMPTZ DEFAULT now()",
        ");",
        "",
        "-- Indexes for performance",
        "CREATE INDEX ON node(type);",
        "CREATE INDEX ON edge(type);",
        "CREATE INDEX ON edge(src);",
        "CREATE INDEX ON edge(dst);",
        "",
    ]
    
    # Add trigger function
    schema_parts.append(generate_trigger_function(relation_types))
    schema_parts.append("")
    
    # Add trigger
    schema_parts.extend([
        "CREATE TRIGGER trg_check_edge_types "
        "BEFORE INSERT OR UPDATE ON edge "
        "FOR EACH ROW EXECUTE FUNCTION check_edge_types();",
        ""
    ])
    
    # Add unique indexes
    unique_indexes = generate_unique_indexes(relation_types)
    if unique_indexes:
        schema_parts.extend(unique_indexes)
        schema_parts.append("")
    
    return "\n".join(schema_parts)

def main():
    """Main entry point"""
    if len(sys.argv) != 3:
        print("Usage: python scripts/generate_schema.py <ontology_yml> <output_sql>")
        print("Example: python scripts/generate_schema.py ontology/construction.yaml db/schema.sql")
        sys.exit(1)
    
    ontology_path = sys.argv[1]
    output_path = sys.argv[2]
    
    try:
        schema_sql = generate_schema(ontology_path)
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(schema_sql)
        
        print(f"[OK] Generated schema: {output_path}")
        
    except Exception as e:
        print(f"[ERROR] Error generating schema: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
