# 🌱 Smart Planter API

Backend API for the Smart Planter IoT platform.

Built using FastAPI, Firebase Admin SDK, and Firestore to receive, process, analyze, and serve plant sensor data from ESP32 devices.

---

# 🚀 Features

### 📡 IoT Sensor Data Collection

* Receives live ESP32 sensor readings
* Moisture monitoring
* Soil pH tracking
* Day/Night detection
* Plant identification support

### 🔥 Firestore Integration

* Stores historical sensor readings
* Persistent cloud database
* Timestamped sensor history

### 🧠 Plant Health Logic

* Detects low moisture
* Detects excessive watering
* Detects acidic soil
* Detects alkaline soil
* Generates plant health status

### 🔐 API Security

* API key protected endpoints
* Secure backend-only access
* Firebase Admin SDK integration

### 📈 Analytics Support

* Historical sensor queries
* Dashboard-ready JSON responses
* Real-time monitoring support

---

# 🏗 Tech Stack

* FastAPI
* Firebase Admin SDK
* Firestore Database
* Python
* ESP32
* Uvicorn

---

# ⚙ API Architecture

ESP32 Device
↓
FastAPI API
↓
Plant Validation Logic
↓
Firestore Database
↓
Dashboard & Analytics

---

# 📦 Installation

## Clone Repository

```bash 
git clone https://github.com/J1234D/apiforsmartplanter
cd smart-planter-api
```

## Install Dependencies

```bash
uv sync
```

## Run API Server

```bash 
uvicorn main:app --reload
```

---

# 🔑 Environment Variables

Store secrets securely using environment variables or deployment secrets:

* Firebase Admin credentials
* API keys
* Firestore configuration

---

# 📡 Example Sensor Payload

```json
{
  "plant_id": "plant_1",
  "plant_type": "tomato",
  "moisture": 62,
  "ph": 6.4,
  "is_day": true
}
```

---

# 🌿 Plant Rules System

The API includes configurable plant health rules such as:

* Minimum moisture
* Maximum moisture
* Minimum pH
* Maximum pH

Used to automatically determine plant health conditions.

---

# 📈 Future Plans

* WebSocket realtime updates
* AI-powered plant recommendations
* Push notifications
* Device authentication
* Multi-device support
* Sensor anomaly detection
* Battery monitoring
* Solar charging analytics

---

# 🧠 Why I Built This

This API was built as part of a full-stack IoT learning project to understand how real-world smart monitoring systems work.

The goal was to connect hardware sensors, backend APIs, cloud databases, authentication systems, and dashboards into one complete platform.

---

# 📜 License

MIT License
