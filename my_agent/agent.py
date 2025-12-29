from google.adk.agents.llm_agent import Agent

# Mock tool implementation
import datetime
import pytz
from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    try:
        geolocator = Nominatim(user_agent="time_agent")
        location = geolocator.geocode(city)
        if location is None:
            return {"status": "error", "message": f"Could not find location for city: {city}"}

        tf = TimezoneFinder()
        tz_name = tf.timezone_at(lng=location.longitude, lat=location.latitude)
        if not tz_name:
            return {"status": "error", "message": f"Could not determine timezone for city: {city}"}
        
        tz = pytz.timezone(tz_name)
        now = datetime.datetime.now(tz)
        time_str = now.strftime("%I:%M %p")
        return {"status": "success", "city": city, "time": time_str}
    except Exception as e:
        return {"status": "error", "message": str(e)}

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a helpful assistant that tells the current time in cities. Use the 'get_current_time' tool for this purpose.",
    tools=[get_current_time],
)
