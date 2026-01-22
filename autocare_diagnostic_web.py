import streamlit as st
import pandas as pd
from datetime import datetime
import os

# ===============================
# APP TITLE
# ===============================
APP_TITLE = "Heavy Equipment Division  Diagnostic Assistant"
APP_SUBTITLE = " Detection & Workshop Inspection Tool"

st.title(APP_TITLE)
st.subheader(APP_SUBTITLE)

# Vehicle ID input
vehicle_id = st.text_input("Vehicle ID / Plate (Optional):", "")

# ===============================
# SYMPTOMS LIST
# ===============================
symptoms_list = [
    "Hard Starting", "Engine Knocking", "Misfire / Rough Idle", "Power Loss",
    "Poor Mileage", "Overheating", "Strange Engine Noise", "Black Smoke",
    "Blue Smoke", "White Smoke", "Strong Fuel Smell", "Excessive Emission",
    "Low Coolant", "Radiator Leak", "Water Pump Noise", "High Oil Consumption",
    "Oil Leak", "Dirty Oil", "Brake Pedal Soft", "Brake Grinding", "Brake Vibration",
    "Brake Warning Light", "Battery Weak", "Dim Headlights", "Alternator Warning",
    "Starter Issue", "Gear Slippage", "Hard Shifting", "Clutch Slipping",
    "Transmission Fluid Leak", "Transmission Noise", "Steering Pull",
    "Uneven Tire Wear", "Steering Vibration", "Loose Steering",
    "Low Tire Pressure", "Tire Noise", "AC Weak Cooling", "AC Strange Noise",
    "Heater Not Working", "Fuel Smell Inside", "Engine Stalling", "Rough Acceleration"
]

# Multiple select for symptoms
selected_symptoms = st.multiselect("Select Symptoms", symptoms_list)

# ===============================
# FAULT RULES & SUGGESTIONS
# ===============================
fault_rules = {
    "Weak Battery": ["Hard Starting", "Battery Weak", "Dim Headlights", "Starter Issue"],
    "Engine Knock": ["Engine Knocking", "Misfire / Rough Idle", "Strange Engine Noise"],
    "Oil Burning": ["High Oil Consumption", "Oil Leak", "Dirty Oil", "Blue Smoke"],
    "Cooling System Fault": ["Overheating", "Low Coolant", "Radiator Leak", "Water Pump Noise"],
    "Brake System Fault": ["Brake Pedal Soft", "Brake Grinding", "Brake Vibration", "Brake Warning Light"],
    "Transmission Fault": ["Gear Slippage", "Hard Shifting", "Clutch Slipping", "Transmission Fluid Leak", "Transmission Noise"],
    "Suspension Issue": ["Steering Pull", "Uneven Tire Wear", "Steering Vibration", "Loose Steering"],
    "Tire/Wheel Issue": ["Low Tire Pressure", "Tire Noise"],
    "Fuel System Issue": ["Fuel Smell Inside", "Engine Stalling", "Rough Acceleration", "Strong Fuel Smell"],
    "AC/Climate Issue": ["AC Weak Cooling", "AC Strange Noise", "Heater Not Working"],
}

fault_suggestions = {
    "Weak Battery": "Check battery voltage, terminals, alternator",
    "Engine Knock": "Check fuel quality, ignition timing, spark plugs, sensors",
    "Oil Burning": "Inspect piston rings, valve seals, and oil level",
    "Cooling System Fault": "Check radiator, coolant, hoses, water pump, coolant sensor",
    "Brake System Fault": "Inspect brake pads, discs, fluid, warning lights, brake sensor",
    "Transmission Fault": "Check clutch, gearbox, fluid level, transmission noise",
    "Suspension Issue": "Inspect shocks, struts, steering components, tire alignment",
    "Tire/Wheel Issue": "Check tire pressure, tread, wheel balance",
    "Fuel System Issue": "Check fuel pump, injectors, fuel lines, filters, sensors",
    "AC/Climate Issue": "Check AC compressor, refrigerant, blower motor, heater",
}

# ===============================
# DIAGNOSE BUTTON
# ===============================
if st.button("DIAGNOSE"):
    if not selected_symptoms:
        st.warning("No symptoms selected. Cannot diagnose.")
    else:
        detected_faults = []
        for fault, rule_symptoms in fault_rules.items():
            if any(sym in selected_symptoms for sym in rule_symptoms):
                detected_faults.append(fault)

        st.write(f"🔧 Detected Faults for Vehicle {vehicle_id or 'Generic'}:")
        for fault in detected_faults:
            st.write(f"- {fault}")

        st.write("🛠 Suggested Actions:")
        for fault in detected_faults:
            st.write(f"- {fault_suggestions.get(fault, 'General inspection')}")

        st.warning("⚠️ Results are indicative only and may be false; this tool is under testing.")

        # Save history
        history_file = "inspection_history.csv"
        row = {
            "Vehicle_ID": vehicle_id or "Generic",
            "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Symptoms": ",".join(selected_symptoms),
            "Detected_Faults": ",".join(detected_faults)
        }
        if os.path.exists(history_file):
            df_hist = pd.read_csv(history_file)
            df_hist = pd.concat([df_hist, pd.DataFrame([row])], ignore_index=True)

        else:
            df_hist = pd.DataFrame([row])
        df_hist.to_csv(history_file, index=False)

# ===============================
# VIEW HISTORY
# ===============================
if st.button("VIEW HISTORY"):
    history_file = "inspection_history.csv"
    if not os.path.exists(history_file):
        st.info("No inspection history found.")
    else:
        df_hist = pd.read_csv(history_file)
        if vehicle_id:
            df_hist = df_hist[df_hist["Vehicle_ID"]==vehicle_id]
        if df_hist.empty:
            st.info(f"No inspection history for Vehicle '{vehicle_id}'")
        else:
            st.write(f"Inspection History for {vehicle_id or 'All Vehicles'}")
            st.dataframe(df_hist)

# ===============================
# COPYRIGHT & CAUTION NOTICE
# ===============================
st.markdown("""
---
© 2026 Amrit Tiwari. All rights reserved.  
⚠️ Results are indicative only and may be false; this tool is under testing.
""")

