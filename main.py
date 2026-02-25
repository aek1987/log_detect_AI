from generate_logs import generate_synthetic_logs
from parse_logs import parse_logs, extract_features
from anomaly_detection import detect_anomalies
from visualize import visualize_logs

def main():
    # Lecture du fichier log ou génération synthétique
    try:
        with open("server_large.log", "r", encoding="utf-8") as f:
            logs = f.readlines()
    except FileNotFoundError:
        print("⚠️ Fichier non trouvé. Génération de logs synthétiques...")
        logs = generate_synthetic_logs(500)  # génère 500 logs pour le test

    # Parsing des logs
    df = parse_logs(logs)

    # Extraction des features pour l'IA
    df_features = extract_features(df)

    # Détection des anomalies
    anomalies = detect_anomalies(df_features)

    print("=== Anomalies détectées ===")
    print(anomalies)
   

    # Visualisation
    visualize_logs(df_features)

if __name__ == "__main__":
    main()