import math

# Makeup water chemistry (baseline plant values)
MAKEUP = {
    "calcium":70,
    "silica":25,
    "alkalinity":120,
    "chloride":80,
    "sulfate":50,
    "magnesium":30,
    "conductivity":750
}

# cooling tower flow (example plant value)
RECIRCULATION_FLOW = 500  # m3/hr


# ------------------------------------------------
# DERIVE PARAMETERS USING COC
# ------------------------------------------------

def derive_parameters(COC,pH,calcium,silica,alkalinity):

    chloride = MAKEUP["chloride"] * COC
    sulfate = MAKEUP["sulfate"] * COC
    magnesium = MAKEUP["magnesium"] * COC

    conductivity = MAKEUP["conductivity"] * COC
    TDS = conductivity * 0.65

    temperature = 30
    phosphate = 3
    turbidity = 2
    ORP = 680

    return {
        "COC":COC,
        "pH":pH,
        "calcium":calcium,
        "silica":silica,
        "alkalinity":alkalinity,
        "chloride":chloride,
        "sulfate":sulfate,
        "magnesium":magnesium,
        "conductivity":conductivity,
        "TDS":TDS,
        "temperature":temperature,
        "phosphate":phosphate,
        "turbidity":turbidity,
        "ORP":ORP
    }


# ------------------------------------------------
# LSI CALCULATION
# ------------------------------------------------

def calculate_LSI(pH,TDS,temp,calcium,alkalinity):

    A=(math.log10(TDS)-1)/10
    B=-13.12*math.log10(temp+273)+34.55
    C=math.log10(calcium)-0.4
    D=math.log10(alkalinity)

    pHs=(9.3+A+B)-(C+D)

    LSI=pH-pHs

    return round(LSI,2)


# ------------------------------------------------
# LARSON INDEX
# ------------------------------------------------

def larson_index(chloride,sulfate,alkalinity):

    value=(chloride+sulfate)/alkalinity

    return round(value,2)


# ------------------------------------------------
# RISK DETECTION
# ------------------------------------------------

def detect_risks(data):

    risks = []

    # microbial growth priority
    if data["ORP"] < 650 and data["turbidity"] > 5:
        risks.append("Microbial Growth")
        return risks

    # scaling condition
    if data["LSI"] > 0.6:
        risks.append("Scaling")

    # corrosion condition
    elif data["LSI"] < -0.6:
        risks.append("Corrosion")

    # Larson corrosion condition
    elif data["Larson"] > 1.5 and data["pH"] < 7.2:
        risks.append("High Corrosion")

    # silica scaling
    if data["silica"] > 120:
        risks.append("Silica Scaling")

    if len(risks) == 0:
        risks.append("Normal")

    return risks
# ------------------------------------------------
# DOSAGE CALCULATION
# ------------------------------------------------

def dosage_calculation(ppm):

    kg_per_hr=(ppm * RECIRCULATION_FLOW)/1000

    return round(kg_per_hr,2)


# ------------------------------------------------
# SOLUTION ENGINE
# ------------------------------------------------

def suggest_solutions(data, risks):

    solutions=[]

    if "Scaling" in risks:

        dose = max(5, min(15, data["LSI"]*10))

        solutions.append({
        "Problem":"Scaling",
        "Chemical":"Scale Inhibitor",
        "Dosage ppm":round(dose,2),
        "Action":"Increase blowdown by 10%"
        })


    if "Corrosion" in risks:

        dose = max(8, min(20, data["Larson"]*8))

        solutions.append({
        "Problem":"Corrosion",
        "Chemical":"Corrosion Inhibitor",
        "Dosage ppm":round(dose,2),
        "Action":"Increase alkalinity or adjust pH"
        })


    if "Silica Scaling" in risks:

        solutions.append({
        "Problem":"Silica Scaling",
        "Action":"Increase blowdown by 15%"
        })


    if "Microbial Growth" in risks:

        solutions.append({
        "Problem":"Microbial Growth",
        "Chemical":"Oxidizing Biocide",
        "Dosage ppm":20,
        "Action":"Shock dosing and maintain ORP > 650"
        })


    if "Fouling" in risks:

        solutions.append({
        "Problem":"Fouling",
        "Chemical":"Dispersant",
        "Dosage ppm":10,
        "Action":"Side stream filtration recommended"
        })

    return solutions