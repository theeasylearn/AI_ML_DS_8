# weather_client.py
# Install first: pip install requests
import requests
# 1. The endpoint URL (path) with query parameters (after the ?)
weather_api_url = "https://api.open-meteo.com/v1/forecast"
query_parameters = {
"latitude": 21.77, # Bhavnagar
"longitude": 72.15,
"current": "temperature_2m" # we only want the current temperature
}
# 2. Send a GET request (we are only reading data)
response = requests.get(weather_api_url, params=query_parameters, timeout=10)
# 3. Check the status code
print("Status code:", response.status_code)
# 4. Convert the JSON response body into a Python dictionary
if response.status_code == 200:
    weather_data = response.json()
    current_temperature = weather_data["current"]["temperature_2m"]
    print(f"Current temperature in Bhavnagar: {current_temperature} °C")
else:
    print("Something went wrong:", response.text)