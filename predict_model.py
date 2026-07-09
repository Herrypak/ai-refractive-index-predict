import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error

root = "C:/Users/computer/Downloads/aiProject"
dataBasePath = f"{root}/data"

class predict:
    def __init__():
        return
    
    def predict():
        data = pd.read_csv(f"{dataBasePath}/processed/refractive_index_dataset.csv", encoding="utf-8")

        x = data.drop(columns=["n","formula_pretty"])

        y = data["n"]

        X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.9,random_state=42)

        model = joblib.load(f"{dataBasePath}/processed/dump.pkl")

        prediction = model.predict(X_test)

        return {
            "prediction": prediction,
            "R2": r2_score(y_test, prediction),
            "MAE": mean_absolute_error(y_test, prediction),
        }