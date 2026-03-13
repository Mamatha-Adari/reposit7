

# Create your views here.
import requests
from django.shortcuts import render

def ulist(request):
    response = requests.get("https://jsonplaceholder.typicode.com/users/")
    users = response.json()
    return render(request, "users.html", {"users": users})

def weather_view(request):

    weather_data = {}
    error = ""

    if request.method == "POST":
        city = request.POST.get("city")

        api_key = "2178c2d3be1feeb044470c3108d640ff"

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)
        data = response.json()

        if data.get("cod") != "404":
            weather_data = {
                "city": city,
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"],
                "description": data["weather"][0]["description"]
            }
        else:
            error = "City not found,Please enter a valid city."

    context = {
        "weather": weather_data,
        "error": error
    }

    return render(request, "wthrfile.html", context)