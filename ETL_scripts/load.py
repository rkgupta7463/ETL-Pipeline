import os
import pandas as pd
from sqlalchemy.engine import URL
from sqlalchemy import create_engine
from dotenv import load_dotenv
from scripts.transform import transform_data

# Load variables from the .env file
load_dotenv()

def get_db_engine():
    """Creates a SQLAlchemy engine using a structured URL object."""
    
    # 1. Safely build the connection URL without risky string formatting
    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )
    
    # 2. Pass the secure URL directly to create_engine
    engine = create_engine(connection_url)
    return engine


def load_data_to_postgres(df: pd.DataFrame, table_name: str):
    """Loads a pandas DataFrame into a PostgreSQL table."""
    try:
        engine = get_db_engine()
        
        print(f"Connecting to PostgreSQL and loading data into table '{table_name}'...")
        
        # Ingest dataframe into the database
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists='append', # 'append' adds data, 'replace' drops/recreates table
            index=False         # Don't write the pandas dataframe index as a column
        )
        
        print("Data loaded successfully!")
        
    except Exception as e:
        print(f"An error occurred while loading to the database: {e}")

# ====== invoking the load function
df=transform_data()
load_data_to_postgres(df=df,table_name='categories')