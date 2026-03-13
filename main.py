import joblib
from cooling_model import train_model

print("Training model...")

model = train_model()

joblib.dump(model,"cooling_model.pkl")

print("Model saved successfully")