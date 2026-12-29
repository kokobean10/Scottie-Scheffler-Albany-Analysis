# scottie_analysis.py
import pandas as pd

df = pd.read_csv("ScottieData(2).csv")

print(df.head())

scottie = df[df["Player_Name"] == "Scheffler, Scottie"]

print("\nScottie Scheffler:")
print(scottie)
metrics = [
    "Sg:Putting",
    "Sg: Arg",
    "Sg: Approach",
    "Sg: Ott",
    "Sg: Tee To Green",
    "Sg Total"
]

field = df[df["Player_Name"] != "Scheffler, Scottie"]

scottie_stats = scottie[metrics].iloc[0]
field_avg = field[metrics].mean()

comparison = pd.DataFrame({
    "Scottie": scottie_stats,
    "Field Average": field_avg
})

comparison["Difference"] = (
    comparison["Scottie"] - comparison["Field Average"]
)

print("\nScottie vs Field:")
print(comparison.round(3))
comparison.index.name = "Metric"
comparison.to_csv("scottie_vs_field.csv")
df["Top_5_Rate"] = df["Top_5"] / df["Events_Played"]

print(df[["Player_Name", "Top_5_Rate"]])
sg_metrics = [
    "Sg:Putting",
    "Sg: Arg",
    "Sg: Approach",
    "Sg: Ott"
]

correlation = df[sg_metrics + ["Top_5_Rate"]].corr()

results = correlation["Top_5_Rate"].drop("Top_5_Rate")

results = results.sort_values(ascending=False)

print("\nCorrelation with Top-5 Finish Rate:")
print(results.round(3))
correlation_df = results.reset_index()

correlation_df.columns = ["Metric", "Correlation"]

correlation_df["Sample_Size"] = correlation_df["Metric"].map(
    lambda metric: df[[metric, "Top_5_Rate"]].dropna().shape[0]
)

print(correlation_df)

correlation_df.to_csv("albany_correlations.csv", index=False)