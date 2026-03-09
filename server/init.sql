CREATE TABLE IF NOT EXISTS metrics (
    id SERIAL PRIMARY KEY,
    device_id TEXT,
    temperature FLOAT,
    cpu_usage FLOAT,
    thermal_state TEXT,
    timestamp TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS bt_runs (
    id SERIAL PRIMARY KEY,
    run_id TEXT,
    device_id TEXT,
    result TEXT,
    start_ts TIMESTAMPTZ,
    end_ts TIMESTAMPTZ,
    thermal_during_test BOOLEAN DEFAULT FALSE
);
