from flask import Flask, render_template, request
import requests

app = Flask(__name__)


def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    nearest = data["nearest_area"][0]
    current = data["current_condition"][0]
    today = data["weather"][0]
    astronomy = today["astronomy"][0]

    return {
        # Location
        "city": nearest["areaName"][0]["value"],
        "region": nearest["region"][0]["value"],
        "country": nearest["country"][0]["value"],
        "latitude": nearest["latitude"],
        "longitude": nearest["longitude"],
        # Current conditions
        "temp_c": current["temp_C"],
        "temp_f": current["temp_F"],
        "feels_like_c": current["FeelsLikeC"],
        "feels_like_f": current["FeelsLikeF"],
        "description": current["weatherDesc"][0]["value"],
        "observed_at": current["localObsDateTime"],
        # Atmosphere
        "humidity": current["humidity"],
        "pressure": current["pressure"],
        "visibility_km": current["visibility"],
        "cloud_cover": current["cloudcover"],
        "uv_index": current["uvIndex"],
        # Wind
        "wind_speed_kmph": current["windspeedKmph"],
        "wind_speed_mph": current["windspeedMiles"],
        "wind_dir": current["winddir16Point"],
        "wind_deg": current["winddirDegree"],
        # Precipitation
        "precip_mm": current["precipMM"],
        # Today's forecast
        "max_temp_c": today["maxtempC"],
        "min_temp_c": today["mintempC"],
        "max_temp_f": today["maxtempF"],
        "min_temp_f": today["mintempF"],
        "avg_temp_c": today["avgtempC"],
        "uv_index_day": today["uvIndex"],
        "sun_hours": today["sunHour"],
        # Astronomy
        "sunrise": astronomy["sunrise"],
        "sunset": astronomy["sunset"],
        "moonrise": astronomy["moonrise"],
        "moonset": astronomy["moonset"],
        "moon_phase": astronomy["moon_phase"],
        "moon_illumination": astronomy["moon_illumination"],
    }


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()
        if city:
            try:
                weather = get_weather(city)
            except requests.exceptions.HTTPError:
                error = f"City '{city}' not found. Please try again."
            except Exception:
                error = "Failed to fetch weather. Check your internet connection."

    return render_template("index.html", weather=weather, error=error)


if __name__ == "__main__":
    app.run(debug=True)
