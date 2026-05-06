import requests
api_key = "df967a577eb7bfafe3fda6806774d70a"
city = input("Enter city name")
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response=requests.get(url)
data=response.json()

if response.status_code == 200:
    print(f"nWeather in {data['name']}:")
    print(f"Temperature {data['main']['temp']}C")
    print(f"Weather  {data['weather'][0]['description']}")
    print(f"Humidity  {data['main']['humidity']}%")
    print(f"wind speed : {data['wind']['speed']}m/s")
else:
    print(f"error :  {data['message']}")



    


