from flask import Flask
from flask_cors import CORS
from app.api.routes import api_bp

app = Flask(__name__)

# Blueprint'e CORS uygulandı, tüm kaynaklara izin verildi
CORS(api_bp, resources={r"/*": {"origins": "*"}})

# /api altına api_bp blueprint'i kaydedildi
app.register_blueprint(api_bp, url_prefix="/api")

@app.route("/")
def index():
    return "API çalışıyor."

if __name__ == '__main__':
    app.run(debug=True, port=5000, host="0.0.0.0")  # Erişim Tüm IP'lere Açıldı
