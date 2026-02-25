import random
import datetime

def generate_synthetic_logs(num_logs=1000):
    """Génère des logs synthétiques pour tests IA"""
    logs = []
    status_codes = [200, 301, 404, 500]
    
    for _ in range(num_logs):
        ip = ".".join(map(str, (random.randint(0, 255) for _ in range(4))))
        status = random.choice(status_codes)
        date = datetime.datetime.now() - datetime.timedelta(seconds=random.randint(0, 100000))
        logs.append(f"{ip} - - [{date.strftime('%d/%b/%Y:%H:%M:%S')}] \"GET /index.html HTTP/1.1\" {status} -")
    
    return logs

# Test rapide
if __name__ == "__main__":
    logs = generate_synthetic_logs(5)
    for log in logs:
        print(log)