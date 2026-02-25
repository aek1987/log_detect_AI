import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

def visualize_logs(df):
    plt.figure(figsize=(12,6))
    sns.histplot(df['hour'], bins=24, kde=True)
    plt.title("Distribution des logs par heure")
    plt.xlabel("Heure")
    plt.ylabel("Nombre de logs")
    plt.show()

    plt.figure(figsize=(12,6))
    sns.countplot(x='day_of_week', data=df)
    plt.title("Distribution des logs par jour de la semaine")
    plt.xlabel("Jour")
    plt.ylabel("Nombre de logs")
    plt.show()