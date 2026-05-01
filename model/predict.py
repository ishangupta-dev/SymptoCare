import joblib
import pandas as pd

model = joblib.load("model/symptocare_model.pkl")
symptoms = [
    "fever","cough","cold","headache","body_pain","fatigue","vomiting","diarrhea","breathing_problem",
    "chest_pain","abdominal_pain","acidity","dizziness","sweating","high_sugar","high_bp","low_hemoglobin"
]
user_input = []
print("Answer symptoms with 1 for Yes and 0 for No:\n")
for symptom in symptoms:
    value = int(input(f"Do you have {symptom.replace('_', ' ')}? "))
    user_input.append(value)
input_data = pd.DataFrame([user_input], columns=symptoms)
prediction = model.predict(input_data)
print("\nPredicted Disease:", prediction[0])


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
print("Severity:", severity)
print("Risk Level:", risk)
print("\nNote: This is not a doctor’s diagnosis. Please consult a doctor.")


health_advice = {
    "Common Cold": {
        "precautions": "Rest, warm fluids, avoid cold items.",
        "medicine": "Paracetamol, steam inhalation.",
        "doctor": "Consult if symptoms persist >3 days."
    },
    "Flu": {
        "precautions": "Rest, hydration, avoid contact.",
        "medicine": "Paracetamol for fever.",
        "doctor": "Consult if fever is high or breathing issue."
    },
    "Fever": {
        "precautions": "Stay hydrated, rest well.",
        "medicine": "Paracetamol.",
        "doctor": "Consult if fever >3 days."
    },
    "Dengue": {
        "precautions": "Avoid mosquito bites, hydration.",
        "medicine": "Paracetamol only (no aspirin).",
        "doctor": "Immediate consultation required."
    },
    "Malaria": {
        "precautions": "Avoid mosquitoes, keep surroundings clean.",
        "medicine": "Antimalarial drugs (doctor prescribed).",
        "doctor": "Consult immediately."
    },
    "Typhoid": {
        "precautions": "Clean food/water, rest.",
        "medicine": "Antibiotics (doctor prescribed).",
        "doctor": "Consult immediately."
    },
    "Migraine": {
        "precautions": "Avoid stress, proper sleep.",
        "medicine": "Pain relievers.",
        "doctor": "Consult if frequent."
    },
    "Food Poisoning": {
        "precautions": "Hydration, light food.",
        "medicine": "ORS, antiemetics.",
        "doctor": "Consult if severe vomiting/diarrhea."
    },
    "Gastritis": {
        "precautions": "Avoid spicy food, eat on time.",
        "medicine": "Antacids.",
        "doctor": "Consult if persistent pain."
    },
    "Asthma": {
        "precautions": "Avoid dust, smoke.",
        "medicine": "Inhalers (doctor prescribed).",
        "doctor": "Immediate consultation if breathing worsens."
    },
    "Pneumonia": {
        "precautions": "Rest, avoid cold exposure.",
        "medicine": "Antibiotics (doctor prescribed).",
        "doctor": "Urgent consultation needed."
    },
    "COVID-like Infection": {
        "precautions": "Isolation, hygiene.",
        "medicine": "Paracetamol, rest.",
        "doctor": "Consult if oxygen level drops."
    },
    "Hypertension": {
        "precautions": "Low salt diet, exercise.",
        "medicine": "BP medicines (prescribed).",
        "doctor": "Regular checkups required."
    },
    "Diabetes": {
        "precautions": "Control sugar, exercise.",
        "medicine": "Insulin/medication.",
        "doctor": "Regular monitoring needed."
    },
    "Anemia": {
        "precautions": "Iron-rich diet.",
        "medicine": "Iron supplements.",
        "doctor": "Consult for deficiency check."
    }
}