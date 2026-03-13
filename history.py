import pandas as pd

def simulate_history(days=120):
    makeup = {
        "pH": 7.2,
        "calcium": 60,
        "alkalinity": 80,
        "silica": 25,
        "temperature": 27,
        "ORP": 720,
        "turbidity": 0.5
    }

    data = []

    COC = 1

    for day in range(days):

        # evaporation increases concentration
        COC += 0.05

        if COC > 7:   # plant performs blowdown
            COC = 3

        calcium = makeup["calcium"] * COC
        alkalinity = makeup["alkalinity"] * COC
        silica = makeup["silica"] * COC
        chloride = makeup["chloride"] * COC
        sulfate = makeup["sulfate"] * COC
        TDS = makeup["TDS"] * COC

        pH = makeup["pH"] + (0.1 * (COC - 1))

        data.append([
            day, COC, pH, calcium, alkalinity, silica,
            chloride, sulfate, TDS
        ])

    columns = [
        "day","COC","pH","calcium","alkalinity",
        "silica","chloride","sulfate","TDS"
    ]

    df = pd.DataFrame(data, columns=columns)

    df.to_csv("cooling_history.csv", index=False)

    print("Historical dataset created")


if __name__ == "__main__":
    simulate_history()