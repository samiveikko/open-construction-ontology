-- Generated schema from Open Construction Ontology
-- This file is auto-generated. Do not edit manually.
-- Generated from: ontology/construction.yaml

-- Postgres schema with whitelist checks
CREATE TABLE node (
  id BIGSERIAL PRIMARY KEY,
  type TEXT NOT NULL CHECK (type IN ('Project','Phase','TaskType','Task','Resource','Area','Risk','DelayEvent','Weather','WorkArea','PresenceEvent','ZoneEvent','DwellMeasurement','ResourcePerson')),
  label TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE node_attr (
  node_id BIGINT REFERENCES node(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  value TEXT,
  PRIMARY KEY (node_id, name)
);

CREATE TABLE edge (
  id BIGSERIAL PRIMARY KEY,
  type TEXT NOT NULL CHECK (type IN ('HAS_PHASE','HAS_TASK','INSTANCE_OF','LOCATED_IN','USES_RESOURCE','DEPENDS_ON','HAS_RISK','CAUSED_DELAY','RELATED_TO_WEATHER','SUBAREA_OF','WORKS_IN','PRESENCE_OF','ZONE_EVENT_OF','IN_WORKAREA','DWELL_OF','DWELL_IN','DWELL_ON_TASK','IS_PERSON')),
  src BIGINT NOT NULL REFERENCES node(id) ON DELETE CASCADE,
  dst BIGINT NOT NULL REFERENCES node(id) ON DELETE CASCADE,
  weight REAL,
  ctx_bucket DATE,
  properties JSONB DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ DEFAULT now()
);

-- Indexes for performance
CREATE INDEX ON node(type);
CREATE INDEX ON edge(type);
CREATE INDEX ON edge(src);
CREATE INDEX ON edge(dst);

CREATE OR REPLACE FUNCTION check_edge_types() RETURNS trigger AS $$
DECLARE src_type TEXT; dst_type TEXT;
BEGIN
  SELECT type INTO src_type FROM node WHERE id = NEW.src;
  SELECT type INTO dst_type FROM node WHERE id = NEW.dst;
  IF NEW.type='HAS_PHASE' AND NOT (src_type='Project' AND dst_type='Phase') THEN RAISE EXCEPTION 'HAS_PHASE must be Project->Phase'; END IF;
  IF NEW.type='HAS_TASK' AND NOT (src_type='Phase' AND dst_type='Task') THEN RAISE EXCEPTION 'HAS_TASK must be Phase->Task'; END IF;
  IF NEW.type='INSTANCE_OF' AND NOT (src_type='Task' AND dst_type='TaskType') THEN RAISE EXCEPTION 'INSTANCE_OF must be Task->TaskType'; END IF;
  IF NEW.type='LOCATED_IN' AND NOT (src_type='Task' AND dst_type='Area') THEN RAISE EXCEPTION 'LOCATED_IN must be Task->Area'; END IF;
  IF NEW.type='USES_RESOURCE' AND NOT (src_type='Task' AND dst_type='Resource') THEN RAISE EXCEPTION 'USES_RESOURCE must be Task->Resource'; END IF;
  IF NEW.type='DEPENDS_ON' AND NOT (src_type='Task' AND dst_type='Task') THEN RAISE EXCEPTION 'DEPENDS_ON must be Task->Task'; END IF;
  IF NEW.type='HAS_RISK' AND NOT (src_type='Task' AND dst_type='Risk') THEN RAISE EXCEPTION 'HAS_RISK must be Task->Risk'; END IF;
  IF NEW.type='CAUSED_DELAY' AND NOT (src_type='DelayEvent' AND dst_type='Task') THEN RAISE EXCEPTION 'CAUSED_DELAY must be DelayEvent->Task'; END IF;
  IF NEW.type='RELATED_TO_WEATHER' AND NOT (src_type='DelayEvent' AND dst_type='Weather') THEN RAISE EXCEPTION 'RELATED_TO_WEATHER must be DelayEvent->Weather'; END IF;
  IF NEW.type='SUBAREA_OF' AND NOT (src_type='WorkArea' AND dst_type='Area') THEN RAISE EXCEPTION 'SUBAREA_OF must be WorkArea->Area'; END IF;
  IF NEW.type='WORKS_IN' AND NOT (src_type='Task' AND dst_type='WorkArea') THEN RAISE EXCEPTION 'WORKS_IN must be Task->WorkArea'; END IF;
  IF NEW.type='PRESENCE_OF' AND NOT (src_type='PresenceEvent' AND dst_type='Resource') THEN RAISE EXCEPTION 'PRESENCE_OF must be PresenceEvent->Resource'; END IF;
  IF NEW.type='ZONE_EVENT_OF' AND NOT (src_type='ZoneEvent' AND dst_type='Resource') THEN RAISE EXCEPTION 'ZONE_EVENT_OF must be ZoneEvent->Resource'; END IF;
  IF NEW.type='IN_WORKAREA' AND NOT (src_type='ZoneEvent' AND dst_type='WorkArea') THEN RAISE EXCEPTION 'IN_WORKAREA must be ZoneEvent->WorkArea'; END IF;
  IF NEW.type='DWELL_OF' AND NOT (src_type='DwellMeasurement' AND dst_type='Resource') THEN RAISE EXCEPTION 'DWELL_OF must be DwellMeasurement->Resource'; END IF;
  IF NEW.type='DWELL_IN' AND NOT (src_type='DwellMeasurement' AND dst_type='WorkArea') THEN RAISE EXCEPTION 'DWELL_IN must be DwellMeasurement->WorkArea'; END IF;
  IF NEW.type='DWELL_ON_TASK' AND NOT (src_type='DwellMeasurement' AND dst_type='Task') THEN RAISE EXCEPTION 'DWELL_ON_TASK must be DwellMeasurement->Task'; END IF;
  IF NEW.type='IS_PERSON' AND NOT (src_type='ResourcePerson' AND dst_type='Resource') THEN RAISE EXCEPTION 'IS_PERSON must be ResourcePerson->Resource'; END IF;
  RETURN NEW;
END; $$ LANGUAGE plpgsql;

CREATE TRIGGER trg_check_edge_types BEFORE INSERT OR UPDATE ON edge FOR EACH ROW EXECUTE FUNCTION check_edge_types();

CREATE UNIQUE INDEX IF NOT EXISTS ux_instance_of ON edge (src) WHERE (type='INSTANCE_OF');
CREATE UNIQUE INDEX IF NOT EXISTS ux_located_in ON edge (src) WHERE (type='LOCATED_IN');
CREATE UNIQUE INDEX IF NOT EXISTS ux_caused_delay ON edge (src) WHERE (type='CAUSED_DELAY');
CREATE UNIQUE INDEX IF NOT EXISTS ux_related_to_weather ON edge (src) WHERE (type='RELATED_TO_WEATHER');
CREATE UNIQUE INDEX IF NOT EXISTS ux_subarea_of ON edge (src) WHERE (type='SUBAREA_OF');
CREATE UNIQUE INDEX IF NOT EXISTS ux_presence_of ON edge (src) WHERE (type='PRESENCE_OF');
CREATE UNIQUE INDEX IF NOT EXISTS ux_zone_event_of ON edge (src) WHERE (type='ZONE_EVENT_OF');
CREATE UNIQUE INDEX IF NOT EXISTS ux_in_workarea ON edge (src) WHERE (type='IN_WORKAREA');
CREATE UNIQUE INDEX IF NOT EXISTS ux_dwell_of ON edge (src) WHERE (type='DWELL_OF');
CREATE UNIQUE INDEX IF NOT EXISTS ux_dwell_in ON edge (src) WHERE (type='DWELL_IN');
CREATE UNIQUE INDEX IF NOT EXISTS ux_dwell_on_task ON edge (src) WHERE (type='DWELL_ON_TASK');
CREATE UNIQUE INDEX IF NOT EXISTS ux_is_person ON edge (src) WHERE (type='IS_PERSON');
