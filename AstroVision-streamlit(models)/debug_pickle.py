import joblib
import traceback

try:
    joblib.load("models/final_catboost_model_for_kepler.pkl")
    print("Loaded OK")
except Exception as e:
    print("ERROR TYPE:", type(e).__name__)
    print("ERROR MSG:", e)
    traceback.print_exc()