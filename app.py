
import streamlit as st
import pandas as pd
import joblib
import time

st.set_page_config(
    page_title="SymptoCare",
    page_icon="🩺",
    layout="wide"
)

model = joblib.load("model/symptocare_model.pkl")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #020617, #0f172a);
    color: white;
}

.hero {
    background: linear-gradient(135deg, #0f766e, #2563eb);
    padding: 42px;
    border-radius: 28px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 15px 40px rgba(37,99,235,0.35);
}

.hero h1 {
    font-size: 52px;
    font-weight: 900;
    margin-bottom: 8px;
}

.hero p {
    font-size: 18px;
    color: #e0f2fe;
}

.glass-card {
    background: rgba(255,255,255,0.08);
    padding: 28px;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,0.14);
    box-shadow: 0 12px 30px rgba(0,0,0,0.25);
    margin-bottom: 25px;
}

.section-title {
    font-size: 24px;
    font-weight: 800;
    color: #e0f2fe;
    margin-bottom: 18px;
}

.stButton>button {
    background: linear-gradient(135deg, #7c3aed, #ec4899);
    color: white;
    border-radius: 18px;
    height: 58px;
    font-size: 18px;
    font-weight: 900;
    border: none;
    box-shadow: 0 10px 28px rgba(236,72,153,0.35);
}

.stButton>button:hover {
    background: linear-gradient(135deg, #16a34a, #15803d);
    color: white;
}
            
.metric-box {
    background: linear-gradient(135deg, #1e293b, #0f172a);
    padding: 24px;
    border-radius: 22px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 8px 22px rgba(0,0,0,0.25);
}

.metric-value {
    font-size: 28px;
    font-weight: 900;
    color: #38bdf8;
}

.metric-label {
    font-size: 14px;
    color: #cbd5e1;
}

.advice-card {
    background: rgba(255,255,255,0.09);
    padding: 24px;
    border-radius: 22px;
    border-left: 6px solid #38bdf8;
    margin-top: 22px;
}

.warning-box {
    background: rgba(249,115,22,0.17);
    border-left: 6px solid #f97316;
    padding: 18px;
    border-radius: 16px;
    color: #fed7aa;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🩺 SymptoCare</h1>
    <p>AI-Based Healthcare Guidance System for Disease Prediction, Severity Analysis & Health Advice</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 📌 SymptoCare")
    st.write("This system predicts possible disease based on selected symptoms.")
    st.write("It also provides severity, risk level, precautions, medicine guidance and doctor advice.")
    st.divider()
    st.warning("Educational purpose only. Not a replacement for a doctor.")

symptoms = [
    "fever", "cough", "cold", "headache", "body_pain", "fatigue",
    "vomiting", "diarrhea", "breathing_problem", "chest_pain",
    "abdominal_pain", "acidity", "dizziness", "sweating",
    "high_sugar", "high_bp", "low_hemoglobin"
]

display_names = {
    "fever": " Fever",
    "cough": " Cough",
    "cold": " Cold",
    "headache": " Headache",
    "body_pain": " Body Pain",
    "fatigue": " Fatigue",
    "vomiting": " Vomiting",
    "diarrhea": " Diarrhea",
    "breathing_problem": " Breathing Problem",
    "chest_pain": " Chest Pain",
    "abdominal_pain": " Abdominal Pain",
    "acidity": " Acidity",
    "dizziness": " Dizziness",
    "sweating": " Sweating",
    "high_sugar": " High Sugar",
    "high_bp": " High BP",
    "low_hemoglobin": " Low Hemoglobin"
}

health_advice = {
    "Common Cold": ("Rest, drink warm fluids, avoid cold items.", "Steam inhalation, saline gargle, paracetamol if needed.", "Consult if symptoms continue for more than 3 days."),
    "Flu": ("Take rest, drink fluids, avoid close contact.", "Paracetamol for fever/body pain.", "Consult if fever is high or breathing issue occurs."),
    "Fever": ("Stay hydrated and take proper rest.", "Paracetamol may help.", "Consult if fever lasts more than 3 days."),
    "Dengue": ("Drink fluids, avoid mosquito bites, monitor platelets.", "Use paracetamol only. Avoid aspirin/ibuprofen.", "Consult doctor immediately."),
    "Malaria": ("Avoid mosquito bites and keep surroundings clean.", "Antimalarial medicine only after doctor confirmation.", "Consult doctor for blood test."),
    "Typhoid": ("Drink clean water, eat light food, maintain hygiene.", "Antibiotics only with prescription.", "Consult doctor if fever continues."),
    "Migraine": ("Avoid stress, bright light, loud sound and lack of sleep.", "Pain relievers may help.", "Consult if headache is frequent or severe."),
    "Food Poisoning": ("Drink ORS/water, eat light food, avoid oily food.", "ORS for dehydration.", "Consult if vomiting/diarrhea is severe."),
    "Gastritis": ("Avoid spicy food, eat on time, avoid excess tea/coffee.", "Antacids may help.", "Consult if pain or acidity continues."),
    "Asthma": ("Avoid dust, smoke, pollution and allergens.", "Use prescribed inhaler only.", "Consult immediately if breathing worsens."),
    "Pneumonia": ("Take rest, avoid smoke and pollution.", "Medicines only after diagnosis.", "Urgent doctor consultation needed."),
    "COVID-like Infection": ("Wear mask, isolate if needed, take rest.", "Paracetamol for fever.", "Consult if oxygen level drops."),
    "Hypertension": ("Reduce salt, avoid stress, exercise regularly.", "BP medicine only if prescribed.", "Regular BP monitoring required."),
    "Diabetes": ("Control sugar intake, exercise, monitor glucose.", "Take diabetes medicine as prescribed.", "Regular doctor follow-up needed."),
    "Anemia": ("Eat iron-rich food like spinach, dates and jaggery.", "Iron supplements only with advice.", "Consult doctor for deficiency test.")
}

left, right = st.columns([1.35, 1])

with left:
    st.markdown('<div class="section-title">✅ Select Your Symptoms</div>', unsafe_allow_html=True)

    user_input = []
    cols = st.columns(3)

    for i, symptom in enumerate(symptoms):
        with cols[i % 3]:
            selected = st.checkbox(display_names[symptom])
            user_input.append(1 if selected else 0)

with right:
    st.markdown('<div class="section-title">📊 Symptoms Summary</div>', unsafe_allow_html=True)

    selected_count = sum(user_input)

    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-value">{selected_count}</div>
        <div class="metric-label">Symptoms Selected</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    predict_btn = st.button("🔍 Predict Disease", use_container_width=True)

if predict_btn:
    if sum(user_input) == 0:
        st.warning("Please select at least one symptom.")
    else:
        with st.spinner("Analyzing symptoms and generating health guidance..."):
            time.sleep(1.5)

        input_data = pd.DataFrame([user_input], columns=symptoms)
        prediction = model.predict(input_data)[0]

        symptom_count = sum(user_input)

        if symptom_count <= 3:
            severity = "Low"
            risk = "Low Risk"
        elif symptom_count <= 6:
            severity = "Medium"
            risk = "Moderate Risk"
        else:
            severity = "High"
            risk = "High Risk"

        precautions, medicine, doctor = health_advice.get(
            prediction,
            ("Take rest and monitor symptoms.", "Avoid self-medication.", "Consult a doctor if symptoms continue.")
        )

        st.markdown("## 🧾 Prediction Result")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{prediction}</div>
                <div class="metric-label">Predicted Disease</div>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{severity}</div>
                <div class="metric-label">Severity Level</div>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{risk}</div>
                <div class="metric-label">Risk Category</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="advice-card">
            <h3>🩺 Health Guidance</h3>
            <p> <b>Precautions:</b> {precautions}</p>
            <p> <b>Basic Medicine Guidance:</b> {medicine}</p>
            <p> <b>Doctor Advice:</b> {doctor}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="warning-box">
            ⚠️ <b>Medical Disclaimer:</b> This system is only for educational guidance.
            It is not a replacement for professional medical diagnosis or treatment.
            Please consult a qualified doctor for proper medical advice.
        </div>
        """, unsafe_allow_html=True)



# & "C:\Program Files\Python313\python.exe" -m streamlit run app.py
