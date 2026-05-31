from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from firebase_config import db

from ntfy_alert import (
    send_alert,
    get_plant_status
)

app = FastAPI()

live_data = {}


class sensor_data(BaseModel):

    plant_id : int
    plant_type : str

    moisture : float
    ph : float
    is_day : bool

    timestamp : datetime


@app.get("/")
def root():

    return {
        "status": "running"
    }


@app.post("/sensor_readings")
def getreadings(sensor_datas: sensor_data):

    global live_data

    LOG_INTERVAL_SECONDS = 1800

    reading_time = sensor_datas.timestamp

    # Convert request data into dictionary
    new_data = sensor_datas.model_dump()
    live_data[
    new_data["plant_id"]
] = new_data

    # ------------------------------
    # GET STATUS USING PLANT TYPE
    # ------------------------------

    status = get_plant_status(

        new_data["plant_type"],
        new_data["moisture"],
        new_data["ph"]

    )

    # ------------------------------
    # SEND ALERTS
    # ------------------------------

    for issue in status:

        if "Needs Water" in issue:

            send_alert(

                f"⚠ Plant #{new_data['plant_id']} "
                f"({new_data['plant_type']}) "
                f"needs water!"

            )

        elif "Too Acidic" in issue:

            send_alert(

                f"🧪 Plant #{new_data['plant_id']} "
                f"({new_data['plant_type']}) "
                f"soil is too acidic!"

            )

        elif "Too Alkaline" in issue:

            send_alert(

                f"🧪 Plant #{new_data['plant_id']} "
                f"({new_data['plant_type']}) "
                f"soil is too alkaline!"

            )

    # ------------------------------
    # GET LAST SAVED READING
    # ------------------------------

    docs = (
        db.collection("sensor_readings")
        .order_by(
            "timestamp",
            direction="DESCENDING"
        )
        .limit(1)
        .stream()
    )

    records = []

    for doc in docs:

        records.append(doc.to_dict())

    if records:

        last_timestamp = datetime.fromisoformat(
            records[0]["timestamp"]
        )

    else:

        last_timestamp = None

    # ------------------------------
    # SAVE DATA ONLY EVERY 30 MINS
    # ------------------------------

    if (

        last_timestamp is None

        or

        (
            reading_time - last_timestamp
        ).total_seconds()

        >= LOG_INTERVAL_SECONDS

    ):

        db.collection("sensor_readings").add({

            "plant_id": new_data["plant_id"],

            "plant_type": new_data["plant_type"],

            "timestamp":
                new_data["timestamp"].isoformat(),

            "moisture":
                new_data["moisture"],

            "ph":
                new_data["ph"],

            "is_day":
                new_data["is_day"]

        })

    return {
        "status": "success"
    }


@app.get("/sensor_readings")
def givereadings():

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

@app.get("/history")
def givehistory():

    docs = (
        db.collection("sensor_readings")
        .stream()
    )

    records = []

    for doc in docs:

        records.append(doc.to_dict())

    return records