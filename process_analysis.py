import pandas as pd
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("sample_production_data.csv")

    df["Defect_Rate"] = df["Defective_Units"] / df["Units_Produced"]
    df["Efficiency_Index"] = df["Units_Produced"] / df["Average_Cycle_Time_Min"]

    print("Production Data Summary")
    print("-----------------------")
    print(df.describe())

    print("\nAverage Defect Rate:", round(df["Defect_Rate"].mean() * 100, 2), "%")
    print("Average Cycle Time:", round(df["Average_Cycle_Time_Min"].mean(), 2), "minutes")
    print("Average Efficiency Index:", round(df["Efficiency_Index"].mean(), 2))

    # Chart 1: Units Produced
    plt.figure()
    plt.plot(df["Day"], df["Units_Produced"], marker="o")
    plt.title("Daily Units Produced")
    plt.xlabel("Day")
    plt.ylabel("Units Produced")
    plt.grid(True)
    plt.savefig("daily_units_produced.png", dpi=200, bbox_inches="tight")

    # Chart 2: Defect Rate
    plt.figure()
    plt.plot(df["Day"], df["Defect_Rate"] * 100, marker="o")
    plt.title("Daily Defect Rate (%)")
    plt.xlabel("Day")
    plt.ylabel("Defect Rate (%)")
    plt.grid(True)
    plt.savefig("daily_defect_rate.png", dpi=200, bbox_inches="tight")

    # Chart 3: Cycle Time
    plt.figure()
    plt.plot(df["Day"], df["Average_Cycle_Time_Min"], marker="o")
    plt.title("Average Cycle Time")
    plt.xlabel("Day")
    plt.ylabel("Cycle Time (minutes)")
    plt.grid(True)
    plt.savefig("cycle_time_trend.png", dpi=200, bbox_inches="tight")

if __name__ == "__main__":
    main()
