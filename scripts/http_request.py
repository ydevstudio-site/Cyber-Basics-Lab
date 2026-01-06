import requests

url = input("URL: ")
response = requests.get(url)

print("Status code:", response.status_code)
print("Headers:", response.headers)
