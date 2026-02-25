from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

def detect_anomalies(df, contamination=0.05):
    df = df.copy()   # 🔥 IMPORTANT
    """
    Détecte anomalies dans les logs
    :param df: DataFrame avec features
    :param contamination: Sensibilité (fraction d'anomalies attendues)
    """
    features = df[['hour', 'day_of_week', 'status']]
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features)
    
    model = IsolationForest(contamination=contamination, random_state=42)
    df['anomaly'] = model.fit_predict(features_scaled)
    
    return df[df['anomaly'] == -1]
