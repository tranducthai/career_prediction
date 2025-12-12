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
        
        # Kiểm tra file tồn tại
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f" Không tìm thấy model tại {MODEL_PATH}. Hãy chạy train_model.py trước!")
            
        # 1. Tải Model, Scaler, Encoder
        self.model = joblib.load(MODEL_PATH)
        self.scaler = joblib.load(SCALER_PATH)
        self.encoder = joblib.load(ENCODER_PATH)
        print("✅ Hệ thống đã sẵn sàng dự đoán!")

    def predict(self, scores_raw, top_k=5, threshold=15):
        """
        Dự đoán nghề nghiệp từ điểm thô.
        :param scores_raw: List 8 chỉ số MI (thang 1-20)
        :param top_k: Số lượng gợi ý muốn lấy
        :param threshold: Ngưỡng lọc độ tin cậy (mặc định 15%)
        """
        # --- BƯỚC 1: TIỀN XỬ LÝ ---
        # Chuyển list thành array 2D
        input_data = np.array([scores_raw])
        
        # Chuẩn hóa (Scale) điểm thô sang thang đo model hiểu (-3 đến +3)
        input_scaled = self.scaler.transform(input_data)

        # --- BƯỚC 2: DỰ ĐOÁN (AI CHẠY) ---
        # Lấy xác suất (%) cho tất cả các nghề
        probabilities = self.model.predict_proba(input_scaled)[0]

        # --- BƯỚC 3: HẬU XỬ LÝ (LỌC KẾT QUẢ) ---
        # Lấy chỉ số (index) của top_k nghề cao nhất
        top_indices = np.argsort(probabilities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            confidence = probabilities[idx] * 100
            
            # Chỉ lấy kết quả nếu độ tin cậy > ngưỡng
            if confidence >= threshold:
                # Dịch số thành tên nghề (Dùng Encoder)
                career_name = self.encoder.inverse_transform([idx])[0]
                results.append({
                    "career": career_name,
                    "confidence": round(confidence, 2)
                })
        
        return results