from app.models import MLModel
from app.data_access import get_user_features


df = get_user_features()

ml_model = MLModel(df)

def predict_program(goal, difficulty):
    return ml_model.predict(goal, difficulty)
