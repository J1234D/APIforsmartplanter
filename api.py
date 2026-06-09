from fastapi import FastAPI, Depends, HTTPException, Security
from fastapi.security import APIKeyHeader
from fastapi.openapi.docs import get_redoc_html
from pydantic import BaseModel
from datetime import datetime
import os
from fastapi.middleware.cors import CORSMiddleware

from firebase_config import db

from ntfy_alert import (
    send_alert,
    get_plant_status
)

# -----------------------------------
# FASTAPI APP
# -----------------------------------

app = FastAPI(

    docs_url=None,
    redoc_url=None,
    openapi_url=None

)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------------
# AUTHENTICATION
# -----------------------------------

api_key_header = APIKeyHeader(
    name="x-api-key"
)

API_KEY = os.getenv("API_KEY")


def verify_key(
    api_key: str = Security(api_key_header)
):

    if api_key != API_KEY:

        raise HTTPException(
            status_code=403,
            detail="Invalid API Key"
        )

    return api_key


# -----------------------------------
# PROTECTED REDOC
# -----------------------------------

@app.get(
    "/redoc",
    include_in_schema=False
)
def protected_redoc(
    api_key: str = Depends(verify_key)
):

    return get_redoc_html(

        openapi_url="/openapi.json",

        title="Smart Planter API Docs"

    )


# -----------------------------------
# PROTECTED OPENAPI JSON
# -----------------------------------

@app.get(
    "/openapi.json",
    include_in_schema=False
)
def protected_openapi(
    api_key: str = Depends(verify_key)
):

    return app.openapi()


# -----------------------------------
# LIVE DATA CACHE
# -----------------------------------

live_data = {}

# -----------------------------------
# ALERT STATE CACHE
# -----------------------------------

last_alert_state = {}

# -----------------------------------
# SENSOR MODEL
# -----------------------------------

class sensor_data(BaseModel):

    plant_id: int

    plant_type: str

    moisture: float

    ph: float

    is_day: bool

    timestamp: datetime


# -----------------------------------
# ROOT
# -----------------------------------

@app.get("/")
def root():

    return {
        "status": "running"
    }


# -----------------------------------
# RECEIVE SENSOR DATA
# -----------------------------------

@app.post("/sensor_readings")
def getreadings(

    sensor_datas: sensor_data,

    api_key: str = Depends(verify_key)

):

    global live_data
    global last_alert_state

    LOG_INTERVAL_SECONDS = 1800

    reading_time = sensor_datas.timestamp

    # -----------------------------
    # CONVERT TO DICT
    # -----------------------------

    new_data = sensor_datas.model_dump()

    # -----------------------------
    # SAVE LIVE DATA
    # -----------------------------

    live_data[
        new_data["plant_id"]
    ] = new_data

    # -----------------------------------
    # GET LAST SAVED RECORD
    # -----------------------------------

    docs = (

        db.collection("sensor_readings")

        .where(
            "plant_id",
            "==",
            new_data["plant_id"]
        )

        .order_by(
            "timestamp",
            direction="DESCENDING"
        )

        .limit(1)

        .stream()

    )

    records = []

    for doc in docs:

        records.append(
            doc.to_dict()
        )

    # -----------------------------------
    # LAST TIMESTAMP
    # -----------------------------------

    if records:

        last_timestamp = datetime.fromisoformat(

            records[0]["timestamp"]

        )

    else:

        last_timestamp = None

    # -----------------------------------
    # SAVE TO FIREBASE
    # -----------------------------------

    if (

        last_timestamp is None

        or

        (

            reading_time
            - last_timestamp

        ).total_seconds()

        >= LOG_INTERVAL_SECONDS

    ):

        print("SAVING TO FIREBASE")

        db.collection(
            "sensor_readings"
        ).add({

            "plant_id":
                new_data["plant_id"],

            "plant_type":
                new_data["plant_type"],

            "timestamp":
                new_data["timestamp"]
                .isoformat(),

            "moisture":
                new_data["moisture"],

            "ph":
                new_data["ph"],

            "is_day":
                new_data["is_day"]

        })

    # -----------------------------------
    # PLANT STATUS
    # -----------------------------------

    status = get_plant_status(

        new_data["plant_type"],

        new_data["moisture"],

        new_data["ph"]

    )

    current_issues = set(status)

    plant_id = new_data["plant_id"]

    previous_issues = last_alert_state.get(
        plant_id,
        set()
    )

    new_issues = current_issues - previous_issues

    # -----------------------------------
    # ALERTS
    # -----------------------------------

    for issue in new_issues:

        if "Needs Water" in issue:

            send_alert(

                f"⚠ Plant "
                f"{plant_id} "
                f"({new_data['plant_type']}) "
                f"needs water!"

            )
        
            if "Too Much Water" in issue:

                send_alert(

                f"⚠ Plant "
                f"{plant_id} "
                f"({new_data['plant_type']}) "
                f"Too Much Water!"

            )

        elif "Too Acidic" in issue:

            send_alert(

                f"🧪 Plant "
                f"{plant_id} "
                f"({new_data['plant_type']}) "
                f"soil is too acidic!"

            )

        elif "Too Alkaline" in issue:

            send_alert(

                f"🧪 Plant "
                f"{plant_id} "
                f"({new_data['plant_type']}) "
                f"soil is too alkaline!"

            )

    # -----------------------------------
    # UPDATE ALERT STATE
    # -----------------------------------

    last_alert_state[plant_id] = current_issues

    return {
        "status": "success"
    }


# -----------------------------------
# LIVE SENSOR DATA
# -----------------------------------

@app.get("/sensor_readings")
def givereadings(

    api_key: str = Depends(verify_key)

):

    if not live_data:

        return {
            "error":
            "No sensor data received yet"
        }

    response = {}

    for plant_id, plant in live_data.items():

        plant_copy = plant.copy()

        plant_copy["timestamp"] = (

            plant_copy["timestamp"]
            .isoformat()

        )

        response[plant_id] = plant_copy

    return response


# -----------------------------------
# HISTORY
# -----------------------------------

@app.get("/history")
def givehistory(

    api_key: str = Depends(verify_key)

):

    docs = (

        db.collection(
            "sensor_readings"
        )

        .order_by(
            "timestamp",
            direction="DESCENDING"
        )

        .limit(1000)

        .stream()

    )

    records = []

    for doc in docs:

        records.append(
            doc.to_dict()
        )

    records.reverse()

    return records