import random

# Ton fichier original
input_file = "server.log"
# Nouveau fichier volumineux
output_file = "server_large.log"

# Nombre de lignes finales souhaité
target_lines = 10000

# Lire les lignes originales
with open(input_file, "r", encoding="utf-8") as f:
    original_logs = f.readlines()

# Générer un nouveau fichier en tirant aléatoirement parmi les lignes originales
large_logs = [random.choice(original_logs) for _ in range(target_lines)]

with open(output_file, "w", encoding="utf-8") as f:
    f.writelines(large_logs)

print(f"✅ Fichier volumineux généré : {output_file} ({target_lines} lignes)")