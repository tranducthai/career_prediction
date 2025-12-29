import pandas as pd
import numpy as np
import joblib
import os
import warnings
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

warnings.filterwarnings('ignore')


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'Dataset Project 404.csv') # Tên file data của bạn
MODEL_DIR = os.path.join(BASE_DIR, 'models')

os.makedirs(MODEL_DIR, exist_ok=True)

def train():
    
    if not os.path.exists(DATA_PATH):
        return

    df = pd.read_csv(DATA_PATH)
    
    # 1. Định nghĩa cột
    feature_cols = [
        'Linguistic', 'Musical', 'Bodily', 'Logical - Mathematical',
        'Spatial-Visualization', 'Interpersonal', 'Intrapersonal', 'Naturalist'
    ]
    target_col = 'Job profession'

    df_clean = df.dropna(subset=feature_cols + [target_col]).copy()

    X = df_clean[feature_cols]
    y = df_clean[target_col]

    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
    )

    rf = RandomForestClassifier(
        n_estimators=100,
        max_depth=5,            
        min_samples_split=2,
        min_samples_leaf=5,    
        class_weight='balanced_subsample',
        max_features='sqrt',
        random_state=42,
        n_jobs=-1
    )
    rf.fit(X_train, y_train)

    acc = accuracy_score(y_test, rf.predict(X_test))

    joblib.dump(rf, os.path.join(MODEL_DIR, 'career_model_rf.pkl'))
    joblib.dump(scaler, os.path.join(MODEL_DIR, 'scaler.pkl'))
    joblib.dump(label_encoder, os.path.join(MODEL_DIR, 'label_encoder.pkl'))

if __name__ == "__main__":
    train()