# mood_tracker.py
import pandas as pd
from datetime import datetime

def log_mood(employee, emotion):
    data = {
        "employee": employee,
        "emotion": emotion,
        "time": datetime.now()
    }
    
    df = pd.DataFrame([data])
    
    try:
        old = pd.read_csv("mood_log.csv")
        df = pd.concat([old, df])
    except:
        pass
    
    df.to_csv("mood_log.csv", index=False)