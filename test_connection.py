import requests

try:
    response = requests.get("http://127.0.0.1:8000")
    print("Status code:", response.status_code)
    print("Response:", response.text[:500])
except Exception as e:
    print("Erreur de connexion :", e)
