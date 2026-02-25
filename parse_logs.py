import pandas as pd
import re

def parse_logs(logs):
    log_entries = []

    log_pattern = re.compile(
        r'(?P<ip>\d+\.\d+\.\d+\.\d+) - - \[(?P<datetime>.*?)\] "(?P<request>.*?)" (?P<status>\d+)'
    )

    for log in logs:
        match = log_pattern.match(log.strip())
        if match:
            log_entries.append(match.groupdict())

    if not log_entries:
        print("⚠️ Aucun log parsé ! Vérifie le format.")
        return pd.DataFrame()

    df = pd.DataFrame(log_entries)

    # 🔥 Conversion automatique (plus sûr)
    df['datetime'] = pd.to_datetime(
    df['datetime'],
    format='%d/%b/%Y:%H:%M:%S %z',
    errors='coerce'
)

    df['status'] = df['status'].astype(int)

    print("Logs parsés avec succès ✅")
    print(df.head())

    return df

def extract_features(df):
    if df.empty:
        return df

    df['hour'] = df['datetime'].dt.hour
    df['day_of_week'] = df['datetime'].dt.dayofweek

    # Features sécurité
    df['is_error'] = df['status'].apply(lambda x: 1 if x >= 400 else 0)
    df['is_night'] = df['hour'].apply(lambda x: 1 if x < 6 else 0)

    return df[['ip', 'hour', 'day_of_week', 'status', 'is_error', 'is_night']]

