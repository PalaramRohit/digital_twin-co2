import pandas as pd
import json

def load_emissions(filepath):
    return pd.read_csv(filepath)

def load_sensors(filepath):
    with open(filepath) as f:
        return json.load(f)
