import streamlit as st
import time
import random
from utils import *
from database import *
from simulation import *

# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Insurance Engine", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
    color: #f1f5f9;
}
.title {
    text-align:center;
    font-size:40px;
    color:#38bdf8;
    font-weight:700;
}
.box {
    padding:15px;
    border-radius:12px;
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.1);
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------
if "user" not in st.session_state:
    st.session_state.user = None

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- LOGIN / REGISTER ----------------
if st.session_state.user is None:

    st.markdown("<div class='title'>🔐 AI Insurance Simulation Engine</div>", unsafe_allow_html=True)

    option = st.radio("Choose", ["Login", "Register"])

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if option == "Register":
        if st.button("Create Account"):
            if register(user, pwd):
                st.success("Account created!")
            else:
                st.error("User already exists")

    else:
        if st.button("Login"):
            if login(user, pwd):
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid credentials")

# ---------------- MAIN APP ----------------
else:

    st.markdown("<div class='title'>🚀 Insurance Simulation Dashboard</div>", unsafe_allow_html=True)

    menu = st.sidebar.radio("Navigation", ["Home", "Simulation", "Dashboard"])

    # ---------------- HOME ----------------
    if menu == "Home":

        city = st.text_input("📍 City")
        income = st.number_input("💰 Income", 100)

        if st.button("Analyze Risk"):

            data = get_weather(city)

            temp = data["main"]["temp"]
            weather = data["weather"][0]["main"]
            aqi = get_aqi(0, 0)

            risk = calculate_risk(temp, weather, aqi)
            payout, reason = calculate_payout(weather, temp, income, aqi)

            st.session_state.history.append(risk)

            st.subheader("🌦 Live Conditions")

            st.markdown(f"""
            <div class='box'>
            🌦 Weather: {weather}<br>
            🌡 Temperature: {temp}°C<br>
            🌫 AQI: {aqi}
            </div>
            """, unsafe_allow_html=True)

            st.metric("Risk Score", risk)

            st.subheader("🧠 AI Insight")
            st.info(simulation_story(weather, temp, aqi, risk, payout))

            st.subheader("🚨 Disaster Level")
            st.warning(disaster_level(risk))

            if payout > 0:
                st.error(f"💸 Payout: ₹{payout}")
            else:
                st.info("No payout triggered")

    # ---------------- SIMULATION ----------------
    elif menu == "Simulation":

        st.subheader("🧪 AI Disaster Simulation Engine")

        if st.button("Start Simulation"):

            scenario = generate_scenario()
            placeholder = st.empty()

            for i in range(6):

                scenario = evolve_scenario(scenario)

                risk = calculate_risk(
                    scenario["temp"],
                    scenario["weather"],
                    scenario["aqi"]
                )

                payout, reason = calculate_payout(
                    scenario["weather"],
                    scenario["temp"],
                    500,
                    scenario["aqi"]
                )

                with placeholder.container():

                    st.markdown(f"""
                    <div class='box'>
                    🌦 Weather: {scenario['weather']}<br>
                    🌡 Temp: {scenario['temp']}°C<br>
                    🌫 AQI: {scenario['aqi']}
                    </div>
                    """, unsafe_allow_html=True)

                    st.metric("Risk Score", risk)

                    st.info(simulation_story(
                        scenario["weather"],
                        scenario["temp"],
                        scenario["aqi"],
                        risk,
                        payout
                    ))

                    st.warning(disaster_level(risk))

                    if payout > 0:
                        st.error(f"💸 Payout: ₹{payout}")

                time.sleep(1)

    # ---------------- DASHBOARD ----------------
    elif menu == "Dashboard":

        st.subheader("📊 Analytics Dashboard")
        st.line_chart(st.session_state.history)

    # ---------------- LOGOUT ----------------
    st.sidebar.markdown("---")
    if st.sidebar.button("🚪 Logout"):
        st.session_state.user = None