# WeatherScope — Flask Weather App
## ISE-II Project | Component 1: Flask

---

## What this does
A web app built with Flask (Python) that:
- Shows a form to enter any city name
- Calls the OpenWeatherMap API to get live weather
- Displays temperature, humidity, wind speed, pressure, visibility

---

## Step-by-Step Setup (Windows)

### Step 1 — Install required libraries
Open Command Prompt and run:
```
pip install flask requests
```

### Step 2 — Get a FREE API Key
1. Go to https://openweathermap.org/api
2. Click "Sign Up" (it's free)
3. After signing in, go to "My API Keys" tab
4. Copy your API key

### Step 3 — Add your API key
Open `app.py` in VS Code or Notepad
Find this line (line 10):
```
API_KEY = "YOUR_API_KEY_HERE"
```
Replace `YOUR_API_KEY_HERE` with your actual key (keep the quotes)

### Step 4 — Run the app
In Command Prompt, navigate to this folder:
```
cd Desktop\weather_flask_app
```
Then run:
```
python app.py
```

### Step 5 — Open in browser
Go to: http://localhost:5000
Type any city name and click "Get Weather"!

---

## File Structure
```
weather_flask_app/
│
├── app.py              ← Main Python file (Flask routes + API calls)
├── requirements.txt    ← List of Python packages needed
├── README.md           ← This file
│
└── templates/
    ├── index.html      ← Main page (search form + weather results)
    └── about.html      ← About page listing all 8 tools
```

---

## Common Errors & Fixes

| Error | Fix |
|-------|-----|
| "City not found" | Check spelling, try adding country e.g. "Mumbai,IN" |
| "Invalid API key" | Wait 10 minutes after creating key — it takes time to activate |
| "No module named flask" | Run: pip install flask requests |
| Port already in use | Change port: app.run(debug=True, port=5001) |

---

## How Flask works (simple explanation)

1. You type a city and click submit
2. The browser sends a POST request to Flask (your Python server)
3. Flask calls the OpenWeatherMap API with your city name
4. The API returns JSON data (temperature, humidity etc.)
5. Flask sends that data to the HTML template
6. The HTML template fills in the data and shows it to you

That's it! Flask is just Python that listens for browser requests.
