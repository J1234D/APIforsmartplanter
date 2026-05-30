from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import pandas as pd
import streamlit as st
from streamlit_gsheets import GSheetsConnection

app = FastAPI()

last_log_time = None
new_data = None

url = "https://docs.google.com/spreadsheets/d/1gXayRgKjMIQbdDOdY2pIJZIt_hkpBh0lCF5P84D5olM/edit?gid=0#gid=0"

conn = st.connection("gsheets", type=GSheetsConnection)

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
    
    global last_log_time, new_data

    LOG_INTERVAL_SECONDS = 3600
    reading_time = sensor_datas.timestamp

    if (
    last_log_time is None
    or (reading_time - last_log_time).total_seconds()
       >= LOG_INTERVAL_SECONDS
):
        # save gsheet
        last_log_time = reading_time

        new_data = sensor_datas.model_dump()
        new_df = pd.DataFrame([new_data])

        currentdata = conn.read(spreadsheet=url)

        gshist = pd.concat([currentdata, new_df], ignore_index=True)
        

        try:
            conn.update(
        spreadsheet=url,
        data=gshist
     )
        except Exception as e:
            print("GSHEET ERROR:", e)
            raise
        
        return {"status": "success"}
       

    
    else:
        new_data = sensor_datas.model_dump()
        return {"status": "success"}


@app.get("/sensor_readings")
def givereadings():
    if new_data is None:
        return {"error": "No sensor data received yet"}

    return new_data

@app.get("/history")
def givehistory():
   
   currentdata = conn.read(spreadsheet=url)
   df_dict = currentdata.to_dict(orient="records")
   return df_dict