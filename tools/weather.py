import urllib.request

def get_weather(location: str) -> str:
    """
    Fetches the current weather for a given location

    Args:
        location (str): The location for which to fetch the weather.

    Returns:
        str: The current weather information for the specified location.
    """
    try:
        url = f"https://wttr.in/{location}?format=3"
        with urllib.request.urlopen(url) as response:
            weather_info = response.read().decode('utf-8')
            return weather_info
        return weather_info
    except Exception as e:
        return f"Error fetching weather data: {e}"