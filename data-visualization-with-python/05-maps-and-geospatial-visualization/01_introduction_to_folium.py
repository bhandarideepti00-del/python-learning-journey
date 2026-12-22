
# ============================================================
# MODULE 5: MAPS AND GEOSPATIAL VISUALIZATION
# TOPIC 1: INTRODUCTION TO FOLIUM
# ============================================================

import folium

# ------------------------------------------------------------
# 1. Understanding Folium
# ------------------------------------------------------------

# Folium is a Python library for creating interactive maps.
# It uses Leaflet.js to display maps in web browsers.

print("Folium Version:", folium.__version__)

# ------------------------------------------------------------
# 2. Creating a Basic World Map
# ------------------------------------------------------------

world_map = folium.Map(
    location=[20, 0],
    zoom_start=2
)

# location specifies the latitude and longitude.
# zoom_start controls the initial zoom level.

world_map.save("01_world_map.html")

print("World map saved successfully!")

# ------------------------------------------------------------
# 3. Creating a Map of Nepal
# ------------------------------------------------------------

nepal_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7
)

nepal_map.save("01_nepal_map.html")

print("Nepal map saved successfully!")

# ------------------------------------------------------------
# 4. Changing Map Styles (Tiles)
# ------------------------------------------------------------

# OpenStreetMap is the default map tile style.

osm_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7,
    tiles="OpenStreetMap"
)

osm_map.save("01_nepal_openstreetmap.html")

# Another style: CartoDB Positron

light_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7,
    tiles="CartoDB positron"
)

light_map.save("01_nepal_light_map.html")

# ------------------------------------------------------------
# 5. Adding Multiple Tile Layers
# ------------------------------------------------------------

layer_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7
)

folium.TileLayer(
    "OpenStreetMap",
    name="OpenStreetMap"
).add_to(layer_map)

folium.TileLayer(
    "CartoDB positron",
    name="Light Map"
).add_to(layer_map)

folium.LayerControl().add_to(layer_map)

layer_map.save("01_nepal_multiple_layers.html")

# LayerControl allows the user to switch map styles.

# ------------------------------------------------------------
# END OF INTRODUCTION TO FOLIUM
# ============================================================
