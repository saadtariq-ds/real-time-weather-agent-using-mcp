from typing import Any, Dict
from mcp.server.fastmcp import FastMCP
from tools.weather import get_weather

mcp = FastMCP("Weather Checker")


@mcp.tool()
async def weather_agent(location: str):
    """
    Agent function to fetch weather information for a given location.
    
    Args:
        location (str): The location for which to fetch the weather information.

    Returns:
        Dict[str, Any]: A dictionary containing the weather information or an error message.
    """
    return get_weather(location)

if __name__ == "__main__":
    mcp.run(transport="stdio")