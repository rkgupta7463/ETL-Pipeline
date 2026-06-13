from scripts.extract import read_csv_file


file_path_filename='data/categories.csv'

def transform_data():
    # 1. Extract the data
    df = read_csv_file(file_path=file_path_filename)
    print("df:- \n",df)
    
    # 2. Handle Null Values
    if df.isnull().values.any():
        print("Found null values! Dropping affected rows...")
        df = df.dropna()
        
    # 3. Handle Duplicate IDs
    # Check if there are any duplicates in the category_id column
    if df['cat_cku'].duplicated().any():
        print("Found duplicate category_sku! Keeping only the first occurrence...")
        
        # This targets just the duplicates in 'category_id' and drops them safely
        df = df.drop_duplicates(subset=['category_id'], keep='first')
        
    return df