from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from datetime import datetime
import random

app = FastAPI()

#Fake Sensor Data (for testing only)
def get_sensor_data():
    return {
        "moisture": random.randint(20, 80),
        "ph": round(random.uniform(5.0, 8.0), 1),
        "temperature": random.randint(20, 40)
    }
   
class sensor_data(BaseModel):
    moisture : float
    ph : float
    temperature : float
    timestamp : datetime

#sensor_readings : Dict[sensor_data] = {}

@app.get("/sensor_readings")
def givereadings():
    data = get_sensor_data()
    return data


