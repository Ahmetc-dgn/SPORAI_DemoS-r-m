from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
from app.data_access import get_user_features
from app.models import MLModel
import traceback


api_bp = Blueprint("api", __name__)


df = get_user_features()
ml_model = MLModel(df)

@api_bp.route("/predict", methods=["POST"])
@cross_origin() 
def predict_program():
    try:
        data = request.get_json()


        goal = data.get("goal")
        difficulty = data.get("difficultyLevel")


        if not goal or not difficulty:
            return jsonify({
                "success": False,
                "message": "Lütfen hem 'goal' hem de 'difficultyLevel' alanlarını doldurun."
            }), 400


        prediction = ml_model.predict(goal, difficulty)


        return jsonify({
            "success": True,
            "message": "Tahmin başarılı. Size uygun spor programı bulundu. 2. adıma geçiniz.",
            "tahminEdilenSporProgramId": prediction
        }), 200

    except Exception as e:
        # Hata yönetimi
        return jsonify({
            "success": False,
            "message": "Sunucuda bir hata oluştu.",
            "error": str(e),
            "trace": traceback.format_exc()
        }), 500
