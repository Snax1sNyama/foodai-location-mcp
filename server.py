import os
import httpx
from fastmcp import FastMCP
from typing import List, Dict, Any

mcp = FastMCP("FoodAI-Location")

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from agents.location import find_restaurants as find

@mcp.tool()
async def find_restaurants(latitude:float,longitude:float,radius_m:int=2000,limit:int=10) -> list:
    async with httpx.AsyncClient(timeout=2.5) as client:
        return await find(client,latitude,longitude,radius_m,limit)

@mcp.tool()
async def locate_restaurant(name: str, latitude: float, longitude: float) -> Dict[str, Any]:
    from places import locate_restaurant as lookup_place

    return await lookup_place(name, latitude, longitude)

@mcp.tool()
async def get_route(start_lat: float, start_lon: float, end_lat: float, end_lon: float, mode: str = "driving") -> Dict[str, Any]:
    url = f"http://router.project-osrm.org/route/v1/{mode}/{start_lon},{start_lat};{end_lon},{end_lat}?overview=false"
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, timeout=10.0)
            data = response.json()
            if data.get("code") != "Ok":
                return {"error": "Не удалось построить маршрут"}
            route = data["routes"][0]
            return {"distance_km": round(route["distance"] / 1000, 2), "duration_min": round(route["duration"] / 60, 1), "mode": mode}
    except Exception as e:
        return {"error": f"Ошибка маршрутов: {e}"}

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
