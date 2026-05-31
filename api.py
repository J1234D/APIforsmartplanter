from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
import json
import os
from ntfy_alert import send_alert,get_plant_status

app = FastAPI()

new_data = None

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
     "https://www.googleapis.com/auth/drive"
]

creds_dict = json.loads(
    os.environ["GOOGLE_CREDENTIALS"]
)

creds = Credentials.from_service_account_info(
    creds_dict,
    scopes=SCOPES
)

client = gspread.authorize(creds)

sheet = client.open_by_url("https://docs.google.com/spreadsheets/d/1gXayRgKjMIQbdDOdY2pIJZIt_hkpBh0lCF5P84D5olM/edit?gid=0#gid=0").sheet1


class sensor_data(BaseModel):
    moisture : float
    ph : float
    is_day : bool
    timestamp : datetime

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/sensor_readings")
def getreadings(sensor_datas:sensor_data):
    
    global new_data

    LOG_INTERVAL_SECONDS = 1800
    reading_time = sensor_datas.timestamp

    records = sheet.get_all_records()

    if records:
        last_timestamp = records[-1]["timestamp"]
    else:
        last_timestamp = None


    if last_timestamp is not None:
        last_timestamp = datetime.fromisoformat(last_timestamp)
    
    new_data = sensor_datas.model_dump()
    
    status = get_plant_status(new_data["moisture"],new_data["ph"])

    for issue in status:

            if "Needs Water" in issue:
                send_alert(
        "⚠ Plant needs water!"
    )

            elif "Too Acidic" in issue:

                send_alert("🧪 Soil is too acidic!")

            elif "Too Alkaline" in issue:

                send_alert("🧪 Soil is too alkaline!")


    if (
    last_timestamp is None
    or (reading_time - last_timestamp).total_seconds()
       >= LOG_INTERVAL_SECONDS
):
        # save gsheet
    
        sheet.append_row([
    new_data["timestamp"].isoformat(),
    new_data["moisture"],
    new_data["ph"],
    new_data["is_day"]
])
    

        return {"status": "success"}
       
        
    else:
        new_data = sensor_datas.model_dump()
        return {"status": "success"}


@app.get("/sensor_readings")
def givereadings():
    if new_data is None:
        return {"error": "No sensor data received yet"}
    
    response = new_data.copy()
    response["timestamp"] = response["timestamp"].isoformat()

    return response

@app.get("/history")
def givehistory():
   records = sheet.get_all_records()
   df = pd.DataFrame(records)
   df_dict = df.to_dict(orient="records")
   return df_dict