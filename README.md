# AI Gig Insurance Simulation Engine

## AI-Powered Parametric Insurance for Gig Workers

---

## Overview

AI Gig Insurance Simulation Engine is a Streamlit-based AI system that analyzes environmental conditions such as weather, temperature, and AQI to estimate risk and automatically calculate insurance payouts for gig workers.

It also includes a simulation engine that models disaster scenarios to test insurance behavior under extreme conditions.

---

## Problem Statement

Gig workers often lose income due to:

- Heavy rain  
- Extreme heat  
- Air pollution  
- Unexpected environmental disruptions  

There is no real-time automatic insurance system to compensate for such losses.

---

## Solution

This project provides an AI-based insurance system that:

- Calculates real-time risk using environmental data  
- Automatically determines insurance payouts  
- Simulates disaster scenarios for stress testing  
- Provides simple AI explanations for decisions  

---

## Features

- Real-time weather-based risk analysis  
- AQI-based risk evaluation  
- Automatic payout calculation  
- AI disaster simulation engine  
- Explainable AI insights  
- Risk history dashboard  
- Login/Register system  

---

## System Workflow

The system follows a structured AI insurance pipeline:

### 1️⃣ User Input
- User enters city and daily income  



### 2️⃣ Data Collection
- Fetch weather data (temperature, condition)  
- Fetch AQI (air quality index)  



### 3️⃣ AI Risk Engine
- Calculates risk score based on:
  - Temperature  
  - Weather condition  
  - AQI level  



### 4️⃣ Insurance Decision Engine
- Calculates:
  - Insurance premium  
  - Payout amount  
- Determines whether payout should be triggered  



### 5️⃣ Explainable AI Layer
- Generates human-readable explanation  
- Shows why risk is high/low  



### 6️⃣ Simulation Engine (Stress Testing Mode)
- Generates random disaster scenarios  
- Simulates changing environmental conditions  
- Tests insurance system under extreme cases  



### 7️⃣ Dashboard
- Displays risk history  
- Shows analytics and trends  

---

## Simulation Engine

- Generates random disaster scenarios  
- Simulates changing weather conditions  
- Dynamically updates risk score  
- Tests insurance payout system under extreme conditions  

---

## Payout Logic

Payout is triggered when:

- High temperature threshold is exceeded  
- AQI reaches unsafe levels  
- Severe weather conditions occur  

---

## Tech Stack

- Python  
- Streamlit  
- Randomized AI simulation logic  
- Rule-based risk engine  

---

## Project Structure

```text
AI-Gig-Insurance-Simulation-Engine/
│
├── app.py
│   └── Main Streamlit application (Home / Simulation / Dashboard)
│
├── utils.py
│   └── Core AI logic:
│       ├── Risk calculation
│       ├── Payout logic
│       ├── AI explanations
│       └── Disaster level classification
│
├── simulation.py
│   └── AI Disaster Simulation Engine:
│       ├── Scenario generation
│       ├── Scenario evolution over time
│       └── Stress testing engine
│
├── database.py
│   └── Authentication system:
│       ├── User registration
│       └── Login validation
│
├── requirements.txt
│   └── Project dependencies
│
└── README.md
    └── Project documentation
```
## Screenshots

### Real-Time Risk Analysis
Displays weather-based risk prediction and insurance payout calculation.

![Home Page](screenshots/home.png)

---

### AI Disaster Simulation Engine
Simulates extreme weather conditions and stress tests insurance logic.

![Simulation Engine](screenshots/simulation.png)

---

### Analytics Dashboard
Shows risk history and system performance over time.

![Dashboard](screenshots/dashboard.png)
---

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```
---

## Example Output
Weather: Thunderstorm
Temperature: 34°C
AQI: 4

Risk Score: 60
Payout: ₹750

AI Insight: Severe weather disruption | Air pollution risk

---

## Impact
- Helps simulate insurance for gig workers
- Demonstrates AI-based decision systems
- Models real-world environmental risk scenarios
---

## Author

Shobika S

AI System Designer & Backend Developer

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.
