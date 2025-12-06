import joblib
import numpy as np

class MLPredictor:
    def __init__(self):
        self.delay_model = joblib.load("ml_models/delay_model.pkl")
        self.hr_model = joblib.load("ml_models/hr_attrition_model.pkl")

    def predict_delay(self, feature_list) -> str:
        x = np.array(feature_list).reshape(1, -1)
        pred = self.delay_model.predict(x)[0]
        return "Delayed" if pred == 1 else "On time"

    def predict_attrition(self, feature_list) -> str:
        x = np.array(feature_list).reshape(1, -1)
        pred = self.hr_model.predict(x)[0]
        return "High attrition risk" if pred == 1 else "Low attrition risk"
