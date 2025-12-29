import os
import joblib
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(BASE_DIR)
ROOT_DIR = os.path.dirname(BACKEND_DIR)


MODEL_DIR = os.path.join(ROOT_DIR, 'predict', 'models')
MODEL_PATH   = os.path.join(MODEL_DIR, 'career_model_rf.pkl')
SCALER_PATH  = os.path.join(MODEL_DIR, 'scaler.pkl')
ENCODER_PATH = os.path.join(MODEL_DIR, 'label_encoder.pkl')

class CareerPredictor:
    def __init__(self):
        
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f" Không tìm thấy model tại {MODEL_PATH}. Hãy chạy train_model.py trước!")
            
        self.model = joblib.load(MODEL_PATH)
        self.scaler = joblib.load(SCALER_PATH)
        self.encoder = joblib.load(ENCODER_PATH)
        print("✅ Hệ thống đã sẵn sàng dự đoán!")

    def predict(self, scores_raw, top_k=5, threshold=0.1):
        """
        Dự đoán nghề nghiệp từ điểm thô.
        :param scores_raw: List 8 chỉ số MI (thang 1-20)
        :param top_k: Số lượng gợi ý muốn lấy
        :param threshold: Ngưỡng lọc độ tin cậy (mặc định 15%)
        """

        input_data = np.array([scores_raw])
        
        input_scaled = self.scaler.transform(input_data)

        probabilities = self.model.predict_proba(input_scaled)[0]
        top_indices = np.argsort(probabilities)[::-1][:top_k]
        top_probs = probabilities[top_indices]

        sum_probs = np.sum(top_probs)
        results = []
        for i, idx in enumerate(top_indices):
            raw_confidence = top_probs[i]
            
            # Công thức: Lấy điểm thô / Tổng điểm Top 5
            # Ví dụ: Top 5 cộng lại được 0.4. Ngành A được 0.2 -> Hiển thị 50%
            normalized_confidence = (raw_confidence / sum_probs) * 100
            
            career_name = self.encoder.inverse_transform([idx])[0]
            results.append({
                "career": career_name,
                "raw_score": round(raw_confidence * 100, 2), # Điểm thật (để bạn debug)
                "display_score": round(normalized_confidence, 1) # Điểm hiển thị (để user vui)
            }) 
        
        return results