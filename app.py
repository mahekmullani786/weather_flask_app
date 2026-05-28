from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# -----------------------------------------------
# PASTE YOUR FREE API KEY FROM openweathermap.org
# Sign up free at: https://openweathermap.org/api
# -----------------------------------------------
API_KEY = "7ce1766283164c7965bf884c03708a8e"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    """Fetch weather data for a given city."""
    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"   # Use "imperial" for Fahrenheit
        }
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code == 200:
            return {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temperature": round(data["main"]["temp"]),
                "feels_like": round(data["main"]["feels_like"]),
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"].title(),
                "icon": data["weather"][0]["icon"],
                "wind_speed": data["wind"]["speed"],
                "pressure": data["main"]["pressure"],
                "visibility": data.get("visibility", 0) // 1000,  # Convert to km
                "error": None
            }
        elif response.status_code == 404:
            return {"error": f"City '{city}' not found. Please check the spelling."}
        elif response.status_code == 401:
            return {"error": "Invalid API key. Please check your API key in app.py"}
        else:
            return {"error": f"Could not fetch weather. Error code: {response.status_code}"}

    except requests.exceptions.ConnectionError:
        return {"error": "No internet connection. Please check your network."}
    except Exception as e:
        return {"error": f"Something went wrong: {str(e)}"}


@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    city_input = ""

    if request.method == "POST":
        city_input = request.form.get("city", "").strip()
        if city_input:
            weather = get_weather(city_input)
        else:
            weather = {"error": "Please enter a city name."}

    return render_template("index.html", weather=weather, city=city_input)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
