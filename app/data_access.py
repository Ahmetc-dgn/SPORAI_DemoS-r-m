import pyodbc
import pandas as pd

def get_user_features():
    conn = pyodbc.connect(
        'Driver={SQL Server};'
        'Server=AHMETPC\\SQLEXPRESS01;'
        'Database=ProFitZone;'
        'Trusted_Connection=True;'
    )
    query = "SELECT * FROM dbo.UserFeatures"
    df = pd.read_sql(query, conn)
    conn.close()
    return df
