from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
import pandas as pd

class MLModel:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.model = RandomForestClassifier()
        self.le_goal = LabelEncoder()
        self.le_diff = LabelEncoder()
        self.scaler = StandardScaler()
        self.is_trained = False
        self.train_model()

    def train_model(self):
        try:
            # Gerekli sütunların varlığını kontrol et
            if 'Goal' not in self.df or 'DifficultyLevel' not in self.df or 'SporProgramId' not in self.df:
                raise ValueError("Veri çerçevesi gerekli sütunları içermiyor.")

            # Etiketleme ve ölçekleme
            self.df['Goal'] = self.le_goal.fit_transform(self.df['Goal'])
            self.df['DifficultyLevel'] = self.le_diff.fit_transform(self.df['DifficultyLevel'])

            X = self.df[['Goal', 'DifficultyLevel']]
            y = self.df['SporProgramId']
            X_scaled = self.scaler.fit_transform(X)

            # Modeli eğit
            X_train, _, y_train, _ = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
            self.model.fit(X_train, y_train)
            self.is_trained = True

        except Exception as e:
            print(f"[HATA - Model Eğitimi] {e}")
            self.is_trained = False

    def predict(self, goal: str, difficulty: str) -> int:
        if not self.is_trained:
            raise RuntimeError("Model eğitilmeden tahmin yapılamaz.")

        try:
            goal_encoded = self.le_goal.transform([goal])[0]
            diff_encoded = self.le_diff.transform([difficulty])[0]
            X_scaled = self.scaler.transform([[goal_encoded, diff_encoded]])
            prediction = self.model.predict(X_scaled)[0]
            return int(prediction)

        except ValueError as ve:
            raise ValueError(f"Girilen değerler geçersiz: {ve}")

        except Exception as e:
            raise RuntimeError(f"Tahmin hatası: {e}")
