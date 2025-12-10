import pandas as pd

file_path = "data/Traffic_Incidents_Translated.csv"
df = pd.read_csv(file_path, encoding="utf-8")
# print(len(df))
# print(df.head())
#
# # Check for scooter / micro-mobility keywords in Arabic & English
# scooter_keywords = [
#     "سكوتر", "كهربائية", "دراجة كهربائية",
#     "scooter", "e-scooter", "electric bike", "electric scooter"
# ]
#
# matches = df[df["acci_name"].str.contains("|".join(scooter_keywords), case=False, na=False)]
# print(len(matches))
# matches.head(10)



print(df["acci_name_en"].unique())
