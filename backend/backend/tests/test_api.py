import requests

url = "http://127.0.0.1:5000/predict/heart"

data = {
    "age": 60,
    "chol": 250,
    "trestbps": 150,
    "thalach": 120,
    "cp": 0
}

res = requests.post(url, json=data)
print(res.json())