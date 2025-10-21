import pickle
import os

# Get the absolute path to model.pkl
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")

# Load the model once when the server starts
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

def get_prediction(input_data):
    """
    This function uses the loaded model to make predictions.
    input_data should be a list or array-like structure.
    Example: [[5.1, 3.5, 1.4, 0.2]]
    """
    prediction = model.predict(input_data)
    return prediction.tolist()
