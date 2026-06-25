from flask import Flask
import requests

app = Flask(__name__)

@app.route('/')
def get_weather():
    # Yeh ek demo call hai
    return "Weather App is running! Temperature: 32°C in Karachi."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)