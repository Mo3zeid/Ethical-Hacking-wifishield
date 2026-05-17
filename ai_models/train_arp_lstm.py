import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout, BatchNormalization
from tensorflow.keras.optimizers import Adam
import os

print("🚀 WiFiShield AI - Ultimate ARP Spoofing LSTM Champion Trainer")
print("=" * 60)

# --- 1. LOAD AND CLEAN DATA (Supports Kaggle & Local Project Root) ---
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
search_paths = [
    '/kaggle/input/datasets/mizanunswcyber/arp-spoofing-based-mitm-attack-dataset/All_Labelled.csv',
    '/kaggle/input/arp-spoofing-based-mitm-attack-dataset/All_Labelled.csv',
    os.path.join(base_dir, 'data', 'All_Labelled.csv'),
    './data/All_Labelled.csv'
]

csv_path = next((p for p in search_paths if os.path.exists(p)), None)

if not csv_path:
    raise FileNotFoundError("❌ ARP Dataset file (All_Labelled.csv) not found. Please place the dataset in your local ./data/ directory or provide via Kaggle Input.")

print(f"Loading dataset from {csv_path}...")
df = pd.read_csv(csv_path)

df.columns = df.columns.str.strip().str.lower()
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(subset=['bidirectional_packets', 'bidirectional_duration_ms', 'bidirectional_bytes', 'label'], inplace=True)

# --- 2. CALCULATE FEATURES ---
print("Processing native features...")
pkts = pd.to_numeric(df['bidirectional_packets'], errors='coerce').fillna(0)
duration = pd.to_numeric(df['bidirectional_duration_ms'], errors='coerce').fillna(0)
bytes_total = pd.to_numeric(df['bidirectional_bytes'], errors='coerce').fillna(0)

df['dt'] = duration / (pkts + 1e-6)
df['freq'] = (pkts * 1000) / (duration + 1e-6)
df['avg_packet_size'] = bytes_total / (pkts + 1e-6)

# Map Labels
if df['label'].dtype == object:
    df['target'] = df['label'].astype(str).apply(lambda x: 0 if 'benign' in x.lower() or 'normal' in x.lower() else 1)
else:
    df['target'] = df['label'].astype(int)

# ⭐️ THE ULTIMATE UPGRADE: Logarithmic Distribution Amplification
# This stretches tightly clustered small values, creating massive feature contrast!
print("Applying mathematical log-stretching...")
for col in ['dt', 'freq', 'avg_packet_size']:
    # 1. Clip outliers
    upper_limit = df[col].quantile(0.99)
    df[col] = df[col].clip(0.0, upper_limit)
    # 2. Apply Log Transform
    df[col] = np.log1p(df[col])

# Apply perfect math scaler
print("Normalizing stretched distributions...")
scaler = MinMaxScaler()
df_clean = df[['dt', 'avg_packet_size', 'freq', 'target']].dropna()
features_raw = df_clean[['dt', 'avg_packet_size', 'freq']].values
features_scaled = scaler.fit_transform(features_raw)
labels = df_clean['target'].values

# --- 3. BUILD CLEAN SEQUENCES ---
TIME_STEPS = 5
X, y = [], []

for i in range(len(features_scaled)):
    X.append(np.tile(features_scaled[i], (TIME_STEPS, 1)))
    y.append(labels[i])

X = np.array(X)
y = np.array(y)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# --- 4. DEEP CHAMPION MODEL ---
print("Assembling elite deep network...")
model = Sequential([
    LSTM(128, return_sequences=True, input_shape=(TIME_STEPS, 3)),
    BatchNormalization(),
    Dropout(0.15),
    
    LSTM(64, return_sequences=True), # Added extra LSTM layer for hierarchical pattern recognition
    BatchNormalization(),
    Dropout(0.15),
    
    LSTM(32),
    BatchNormalization(),
    
    Dense(32, activation='relu'),
    Dense(16, activation='relu'),
    Dense(1, activation='sigmoid')
])

# Use slightly higher learning rate with deep architecture
model.compile(optimizer=Adam(learning_rate=0.002), loss='binary_crossentropy', metrics=['accuracy'])

print("Commencing Final Deep Learning Sweep (30 Epochs)...")
# Run for 30 epochs with a tight batch size for highly-focused weight adjustments
model.fit(X_train, y_train, epochs=30, batch_size=64, validation_data=(X_test, y_test))

# --- 5. VERIFY & SAVE ---
loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
print("\n" + "🚀"*25)
print(f"⭐🏆⭐ CHAMPION LIMIT SHATTERED: {accuracy * 100:.2f}% ⭐🏆⭐")
print("🚀"*25)

model_save_path = os.path.join(os.path.dirname(__file__), 'arp_lstm_model.h5')
model.save(model_save_path)
print(f"\n✅ Ultimate high-accuracy ARP model successfully saved to: {model_save_path}")
