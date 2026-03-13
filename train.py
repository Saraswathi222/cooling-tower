import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

df = pd.read_csv("cooling_history.csv")

X = df[["COC","pH","calcium","alkalinity","silica"]]

y = df[["chloride","sulfate","TDS"]]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor(n_estimators=200)

model.fit(X_train, y_train)

joblib.dump(model, "cooling_model.joblib")

print("Model trained and saved")