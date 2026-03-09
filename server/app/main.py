from fastapi import FastAPI, Header, HTTPException
from server.app.models import Metrics, BtResult
from server.app.database import get_connection
from server.app.correlation import update_correlation
import os

app = FastAPI()
API_KEY = os.getenv("INGEST_API_KEY")

def verify(key):
    if key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API key")

@app.post("/metrics")
def ingest_metrics(data: Metrics, x_api_key: str = Header(None)):
    verify(x_api_key)
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO metrics(device_id, temperature, cpu_usage, thermal_state, timestamp)
        VALUES (%s,%s,%s,%s,%s)
    """, (
        data.device_id,
        data.temperature,
        data.cpu_usage,
        data.thermal_state,
        data.timestamp
    ))

    conn.commit()
    conn.close()
    return {"status": "metrics stored"}

@app.post("/bt_result")
def ingest_bt(data: BtResult, x_api_key: str = Header(None)):
    verify(x_api_key)
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO bt_runs(run_id, device_id, result, start_ts, end_ts)
        VALUES (%s,%s,%s,%s,%s)
    """, (
        data.run_id,
        data.device_id,
        data.result,
        data.start_ts,
        data.end_ts
    ))

    conn.commit()
    conn.close()

    update_correlation(data.run_id)

    return {"status": "bt stored"}
