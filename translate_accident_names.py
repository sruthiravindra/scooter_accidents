import pandas as pd
import os
from deep_translator import GoogleTranslator


# load dataset

file_path = "data/Traffic_Incidents.csv"
output_file_path = "data/Traffic_Incidents_Translated.csv"
df = pd.read_csv(file_path, encoding="utf-8")

# inspect basic info
print("Number of columns : ", list(df.columns))
print("Top 5 rows of arabic text in the dataset ", df["acci_name"].head(), "\n")


# translate the arabic text to english
translator = GoogleTranslator(source="auto", target="en")

translated_count = 0  # Global counter


def make_translator_with_counter():

    count = {"translated": 0, "translations": {}}  # Mutable container to hold count

    def translate(text):
        try:
            if pd.isna(text) or not str(text).strip():
                return ""

            if text in count["translations"] and not pd.isna(count["translations"][text]):
                count["translated"] += 1
                print(f"row case 1 : {count['translated']}")
                return count["translations"][text]

            translated_text = translator.translate(str(text))
            if translated_text != text:
                count["translated"] += 1
                count["translations"][text] = translated_text
                print(f"row case 2: {count['translated']}")
            return translated_text
        except Exception as e:
            print(f"Error translating {text[:20]}...:{e}")
            return text

    return translate, count


# Create the function and counter
safe_translate, counter = make_translator_with_counter()

chunk_size = 100
for chunk in pd.read_csv(file_path, encoding="utf-8", chunksize=chunk_size):

    # process each chunk (100 at a time)
    df_chunk = chunk.copy()
    # safe the translated file
    df_chunk["acci_name_en"] = df_chunk["acci_name"].apply(safe_translate)

    # append to output file
    write_header = not os.path.exists(output_file_path)
    df_chunk.to_csv(output_file_path, mode="a", header=write_header, index=False, encoding="utf-8-sig")
    print(f"Translated file saved to {output_file_path}")
    print("Preview::")
    print(df_chunk[["acci_name", "acci_name_en"]].head())


