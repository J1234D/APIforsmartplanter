from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import random
import pandas as pd

app = FastAPI()

#Fake Sensor Data (for testing only)
def get_sensor_data():
    return {
        "moisture": random.randint(20, 80),
        "ph": round(random.uniform(5.0, 8.0), 1),
        "is_day" : random.choice([True, False])
    }
   
class sensor_data(BaseModel):
    moisture : float
    ph : float
    is_day : bool
    timestamp : datetime

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/sensor_readings")
def getreadings():
    pass

@app.get("/sensor_readings")
def givereadings():
    data = get_sensor_data()
    return data

@app.post("/log_data")
def logdata(sensor_datas:sensor_data):
    
    new_data = sensor_datas.model_dump()
    new_df = pd.DataFrame([new_data])
    csvhist = pd.read_csv("sensorhistory.csv")
    csvhist = pd.concat([csvhist, new_df], ignore_index=True)
    csvhist.to_csv("sensorhistory.csv",index=False)

@app.get("/history")
def givehistory():
   df = pd.read_csv("sensorhistory.csv")
   df_dict = df.to_dict(orient="records")
   return df_dict
