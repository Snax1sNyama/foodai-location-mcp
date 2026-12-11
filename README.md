# FoodAI Location MCP

`find_restaurants(latitude, longitude, radius_m=2000, limit=10)` возвращает ближайшие заведения 2ГИС. Для поиска нужен `TWO_GIS_API_KEY`. Поле `gis_id` относится к конкретному филиалу. Доступны также `locate_restaurant` и `get_route`. Основное приложение вызывает поиск внутри процесса FastAPI.
