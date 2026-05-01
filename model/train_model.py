import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
df = pd.read_csv("dataset/symptocare_dataset_180.csv")
X = df.drop("disease", axis=1)
y = df["disease"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
model = RandomForestClassifier(
    n_estimators=500,
    max_depth=10,
    random_state=42
)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Model trained successfully")
print("Accuracy:", accuracy)
joblib.dump(model, "model/symptocare_model.pkl")
print("Model saved successfully")




# & "C:\Program Files\Python313\python.exe" -c "import pandas, sklearn; print('OK')"
# & "C:\Program Files\Python313\python.exe" model/train_model.py