import math


# ----------------------------------
# Index Calculations
# ----------------------------------

def calculate_LSI(pH, TDS, temp, calcium, alkalinity):

    A = (math.log10(TDS) - 1) / 10
    B = -13.12 * math.log10(temp + 273) + 34.55
    C = math.log10(calcium) - 0.4
    D = math.log10(alkalinity)

    pHs = (9.3 + A + B) - (C + D)

    LSI = pH - pHs

    return round(LSI, 2)


def larson_index(chloride, sulfate, alkalinity):

    return round((chloride + sulfate) / alkalinity, 2)


# ----------------------------------
# Risk Detection
# ----------------------------------

def evaluate_risks(data):

    risks = []

    LSI = data["LSI"]
    Larson = data["Larson"]
    silica = data["silica"]
    ORP = data["ORP"]
    turbidity = data["turbidity"]

    # Scaling
    if LSI > 1.5:
        risks.append("Severe Scaling")

    elif LSI >= 0.5:
        risks.append("Moderate Scaling")

    # Corrosion
    if LSI < -1 or Larson > 2:
        risks.append("Severe Corrosion")

    elif LSI < -0.6 or Larson > 1.5:
        risks.append("Moderate Corrosion")

    # Silica scaling
    if silica > 150:
        risks.append("Severe Silica Scaling")

    elif silica > 120:
        risks.append("Moderate Silica Scaling")

    # Microbial growth
    if ORP < 550:
        risks.append("Severe Microbial Growth")

    elif ORP < 650:
        risks.append("Moderate Microbial Growth")

    # Fouling
    if turbidity > 6:
        risks.append("Severe Fouling")

    elif turbidity > 3:
        risks.append("Moderate Fouling")

    if not risks:
        risks.append("Normal")

    return risks


# ----------------------------------
# Dynamic Treatment Engine
# ----------------------------------

def treatment_plan(data):

    actions = []

    LSI = data["LSI"]
    Larson = data["Larson"]
    silica = data["silica"]
    ORP = data["ORP"]
    turbidity = data["turbidity"]


    # ------------------------------
    # SCALE INHIBITOR DOSAGE
    # ------------------------------

    if LSI > 0.6:

        # dosage increases with scaling severity
        severity = LSI - 0.6
        dose = 6 + (severity * 6)

        actions.append({
            "problem": "Scaling",
            "chemical": "Scale Inhibitor",
            "dosage_ppm": round(dose, 2),
            "action": "Control hardness and adjust blowdown"
        })


    # ------------------------------
    # CORROSION INHIBITOR DOSAGE
    # ------------------------------

    corrosion_severity = 0

    if LSI < -0.6:
        corrosion_severity += abs(LSI)

    if Larson > 1.5:
        corrosion_severity += Larson - 1.5


    if corrosion_severity > 0:

        dose = 8 + (corrosion_severity * 6)

        actions.append({
            "problem": "Corrosion",
            "chemical": "Corrosion Inhibitor",
            "dosage_ppm": round(dose, 2),
            "action": "Increase alkalinity and corrosion protection"
        })


    # ------------------------------
    # BIOCIDE DOSAGE
    # ------------------------------

    if ORP < 650:

        deficit = 650 - ORP
        dose = 10 + (deficit * 0.1)

        actions.append({
            "problem": "Microbial Growth",
            "chemical": "Oxidizing Biocide",
            "dosage_ppm": round(dose, 2),
            "action": "Increase disinfectant feed"
        })


    # ------------------------------
    # DISPERSANT DOSAGE
    # ------------------------------

    if turbidity > 3:

        severity = turbidity - 3
        dose = 5 + (severity * 2)

        actions.append({
            "problem": "Fouling",
            "chemical": "Dispersant",
            "dosage_ppm": round(dose, 2),
            "action": "Improve filtration and solids removal"
        })


    # ------------------------------
    # SILICA CONTROL
    # ------------------------------

    if silica > 120:

        excess = silica - 120

        actions.append({
            "problem": "Silica Scaling",
            "chemical": "Operational Control",
            "dosage_ppm": 0,
            "action": f"Increase blowdown to reduce silica by {round(excess,1)} ppm"
        })


    if not actions:

        actions.append({
            "problem": "System Stable",
            "chemical": "None",
            "dosage_ppm": 0,
            "action": "Maintain current chemical program"
        })


    return actions