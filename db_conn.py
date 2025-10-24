from sqlalchemy import create_engine
import pandas as pd
import config
from datetime import datetime

#Establish database connection at the start
try:
    engine = create_engine(
        f"mysql+pymysql://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}:{config.DB_PORT}/{config.DB_NAME}"
    )
    with engine.connect() as conn:
        print("Database connection established successfully!")
except Exception as e:
    print("Database's connection failed:", e)
    engine = None  
    
