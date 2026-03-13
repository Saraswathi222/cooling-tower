def predict_parameters(COC, pH, calcium, alkalinity, silica):

    # Makeup water chemistry (lab tested during installation)
    makeup = {
        "TDS": 250,
        "chloride": 30,
        "sulfate": 28,
        "magnesium": 25
    }

    # Concentration due to COC
    TDS = makeup["TDS"] * COC
    chloride = makeup["chloride"] * COC
    sulfate = makeup["sulfate"] * COC
    magnesium = makeup["magnesium"] * COC

    # conductivity estimation
    conductivity = TDS * 1.5

    # hardness
    hardness = calcium + magnesium

    # clarity indicator
    clarity = max(0, 10 - silica/20)

    return {

        "conductivity": round(conductivity,2),
        "TDS": round(TDS,2),
        "chloride": round(chloride,2),
        "sulfate": round(sulfate,2),
        "magnesium": round(magnesium,2),
        "water_hardness": round(hardness,2),
        "clarity": round(clarity,2)

    }