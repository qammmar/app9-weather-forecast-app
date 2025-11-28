import requests
import os

APIkey = os.getenv("API-KEY")


def get_data(cityname, days,):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={cityname}&appid={APIkey}"
    response = requests.get(url)
    content = response.json()
    filtered_data = content["list"]
    filtered_data = filtered_data[:8*days]
    return filtered_data


if __name__ == "__main__":
    print(get_data(cityname="Tokyo", days=3))
