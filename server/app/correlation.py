from server.app.database import get_connection

def update_correlation(run_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE bt_runs
        SET thermal_during_test = EXISTS (
            SELECT 1 FROM metrics m
            WHERE m.device_id = bt_runs.device_id
            AND m.timestamp BETWEEN bt_runs.start_ts AND bt_runs.end_ts
            AND m.thermal_state IN ('SEVERE','CRITICAL')
        )
        WHERE run_id = %s;
    """, (run_id,))

    conn.commit()
    conn.close()
