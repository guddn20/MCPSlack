import requests

url = "http://127.0.0.1:8000/chat"

data = {'message':'안녕하세요'}

response = requests.post(url, json=data)
print(response.status_code)
print(response.json())