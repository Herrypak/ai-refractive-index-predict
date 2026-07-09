import pandas as pd
from pprint import pprint
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error

root = "C:/Users/computer/Downloads/aiProject"
dataBasePath = f"{root}/data"

data = pd.read_csv(f"{dataBasePath}/processed/refractive_index_dataset.csv", encoding="utf-8")

class train:
    def __init__(self):
        return
    
    def train():
        x = data.drop(columns=["n","formula_pretty"])

        y = data["n"]

        X_train, X_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.9,
        random_state=42
        )

        model = RandomForestRegressor(
            n_estimators=200,
            random_state=42
        )

        model.fit(X_train, y_train)

        joblib.dump(model,f"{dataBasePath}/processed/dump.pkl")