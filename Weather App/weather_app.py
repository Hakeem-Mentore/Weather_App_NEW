from tkinter import *
import customtkinter
import requests

api_key = "b27d3214be48edda7d70d85b63e8cd68"
city = "Brooklyn"
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=imperial"
response = requests.get(url)
data = response.json()

#JSON Potential Info
temp = data['main']['temp']
feels_like = data['main']['feels_like']
humidity = data['main']['humidity']
wind = data['wind']['speed']
rain = data['weather'][0]['description']

general_weather = [temp, feels_like, humidity, wind, rain]

root = customtkinter.CTk()
root.title("Weather App")
root.geometry("900x500")

def button_pressed():
    try: 
        response.status_code == 200
        print(f"General Weather Info: {general_weather}")

    except response == 400:
        print('A required parameter is missing or contains an invalid value in your request')
    except response == 404:
        print('City Not Found')
    
    except response == 429:
        print('Too Many Requests; API call limit reached')

    except response == 500:
        print('An unexpected error occurred with OpenWeatherMap servers')
    
button = customtkinter.CTkButton(master=root, text="button", command=button_pressed)
button.place(relx=.5, rely=.5, anchor="center")

root.mainloop()
