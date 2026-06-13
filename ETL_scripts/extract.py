import pandas as pd

def read_csv_file(file_path):
    df=pd.read_csv(filepath_or_buffer=file_path)
    return df
