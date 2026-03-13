import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.multioutput import MultiOutputRegressor
import math

np.random.seed(42)

# ------------------------------
# DATASET GENERATION
# ------------------------------

def generate_dataset(rows=5000):

    COC = np.random.uniform(3,10,rows)

    makeup_calcium = 70
    makeup_silica = 25
    makeup_alkalinity = 120
    makeup_chloride = 80
    makeup_sulfate = 50
    makeup_magnesium = 30
    makeup_conductivity = 750

    pH = np.random.normal(7.5,0.4,rows)

    calcium = makeup_calcium * COC + np.random.normal(0,15,rows)
    silica = makeup_silica * COC + np.random.normal(0,5,rows)
    alkalinity = makeup_alkalinity * COC + np.random.normal(0,20,rows)

    chloride = makeup_chloride * COC + np.random.normal(0,10,rows)
    sulfate = makeup_sulfate * COC + np.random.normal(0,8,rows)
    magnesium = makeup_magnesium * COC + np.random.normal(0,5,rows)

    conductivity = makeup_conductivity * COC + np.random.normal(0,100,rows)

    TDS = conductivity * 0.65

    temperature = np.random.normal(30,2,rows)

    phosphate = np.random.uniform(1,5,rows)

    turbidity = np.random.uniform(1,6,rows)

    ORP = np.random.uniform(600,750,rows)

    data = pd.DataFrame({
    "COC":COC,
    "pH":pH,
    "calcium":calcium,
    "silica":silica,
    "alkalinity":alkalinity,
    "conductivity":conductivity,
    "TDS":TDS,
    "chloride":chloride,
    "sulfate":sulfate,
    "magnesium":magnesium,
    "temperature":temperature,
    "phosphate":phosphate,
    "turbidity":turbidity,
    "ORP":ORP
    })

    return data


# ------------------------------
# TRAIN MODEL
# ------------------------------

def train_model():

    data = generate_dataset()

    X = data[["COC","pH","calcium","silica","alkalinity"]]

    y = data[[
    "conductivity",
    "TDS",
    "chloride",
    "sulfate",
    "magnesium",
    "temperature",
    "phosphate",
    "turbidity",
    "ORP"
    ]]

    model = MultiOutputRegressor(RandomForestRegressor(n_estimators=200))

    model.fit(X,y)

    return model


# ------------------------------
# CHEMISTRY CALCULATIONS
# ------------------------------

def calculate_LSI(pH,TDS,temp,calcium,alkalinity):

    A = (math.log10(TDS)-1)/10
    B = -13.12*math.log10(temp+273)+34.55
    C = math.log10(calcium)-0.4
    D = math.log10(alkalinity)

    pHs = (9.3 + A + B) - (C + D)

    LSI = pH - pHs

    return LSI


def larson_index(chloride,sulfate,alkalinity):

    return (chloride + sulfate)/alkalinity


# ------------------------------
# RISK DETECTION
# ------------------------------

def detect_risks(data):

    risks=[]

    if data["LSI"] > 0.5:
        risks.append("Scaling")

    if data["LSI"] < -0.5:
        risks.append("Corrosion")

    if data["Larson"] > 1.2:
        risks.append("High Corrosion")

    if data["silica"] > 120:
        risks.append("Silica Scaling")

    if data["ORP"] < 650:
        risks.append("Microbial Growth")

    if data["turbidity"] > 5:
        risks.append("Fouling")

    return risks


# ------------------------------
# SOLUTION ENGINE
# ------------------------------

def suggest_solutions(data,risks):

    solutions=[]

    if "Scaling" in risks:

        dose = min(10,data["LSI"]*8)

        solutions.append({
        "Problem":"Scaling",
        "Chemical":"Scale Inhibitor",
        "Dosage ppm":round(dose,2)
        })

    if "High Corrosion" in risks:

        dose = min(15,data["Larson"]*6)

        solutions.append({
        "Problem":"Corrosion",
        "Chemical":"Corrosion Inhibitor",
        "Dosage ppm":round(dose,2)
        })

    if "Silica Scaling" in risks:

        solutions.append({
        "Problem":"Silica Scaling",
        "Action":"Increase Blowdown 15%"
        })

    if "Microbial Growth" in risks:

        solutions.append({
        "Problem":"Microbial Growth",
        "Chemical":"Oxidizing Biocide",
        "Dosage ppm":20
        })

    return solutions