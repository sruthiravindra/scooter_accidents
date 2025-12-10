import pandas as pd

file_path = "data/Traffic_Incidents_Translated.csv"
output_path = "data/Traffic_Incidents_Cleaned.csv"
df = pd.read_csv(file_path, encoding="utf-8-sig")


scooter_like_keywords = [
    "bicycle", "bike",
    "motorcycle",
    "hit a wall", "hit a tree", "hit a barrier", "column", "sidewalk"
]

df["likely_micro_mobility"] = df["acci_name_en"].str.lower().str.contains("|".join(scooter_like_keywords))

scooter_like = df[df["likely_micro_mobility"] == True]

print("Total scooter-like incidents:", len(scooter_like))
print(scooter_like.head())


# Convert to Clear Accident Categories for Modeling
# We’ll standardize into 5 categories:
# Category	                    Conditions Matched
# Self-Fall / Lost Control	    Hit wall / pole / sidewalk / barrier / object
# Bicycle-Like	                Bicycle crash / degradation / collision
# Motorcycle-Like	            Motorcycle crash / deterioration
# Low-Severity                  Run-over	Run over (simple/eloquent)
# Other	                        Doesn’t fit categories

def classify_micro(text):
    t = text.lower()
    if any(x in t for x in ["wall","tree","barrier","column","sidewalk","object"]):
        return "Self-Fall (Likely Scooter)"
    if "bicycle" in t:
        return "Bicycle-Like (Likely Scooter)"
    if "motorcycle" in t:
        return "Motorcycle-Like (Possible Scooter)"
    if "run over" in t:
        return "Pedestrian Interaction"
    return "Other"


df["micro_mobility_type"] = df["acci_name_en"].apply(classify_micro)


# extract severity into a numeric variable
# Severity Text	Severity Level
# simple / minor	1
# moderate	2
# severe / major	3
# fatal / death	4


def classify_accident_severity(text):
    if "simple" in text or "minor" in text:
        return 1
    if "moderate" in text:
        return 2
    if "severe" in text or "major" in text:
        return 3
    if "fatal" in text or "death" in text:
        return 4
    return 0  # unknown


df["severity_level"] = df["acci_name_en"].apply(classify_accident_severity)

# Save the cleaned dataset
df.to_csv(output_path, index=False, encoding="utf-8-sig")
print(df.head())
