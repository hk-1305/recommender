import pandas as pd

class DataLoader:
    def __init__(self, original_csv:str, preprocessed_csv:str):
        self.original_csv = original_csv
        self.preprocessed_csv = preprocessed_csv

    def load_and_process(self):
        df = pd.read_csv(self.original_csv, encoding='utf-8').dropna()
        required_columns = ['Name', 'Genres', 'synopsis']
        df = df[required_columns]
        df["combined_info"] = ("Title: " + df["Name"] + " " + "Genres: " + df["Genres"] + " " + "Overview" + df["synopsis"])
        df[["combined_info"]].to_csv(self.preprocessed_csv, index=False, encoding='utf-8')
        return self.preprocessed_csv
        
        