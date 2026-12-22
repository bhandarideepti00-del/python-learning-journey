
# ============================================================
# MODULE 5: MAPS AND GEOSPATIAL VISUALIZATION
# TOPIC 2: MAPS WITH MARKERS
# ============================================================

import folium
import pandas as pd
from folium.plugins import MarkerCluster

# ------------------------------------------------------------
# 1. Creating sample location data
# ------------------------------------------------------------

locations = {
    "City": [
        "Kathmandu",
        "Pokhara",
        "Chitwan",
        "Lumbini",
        "Dharan"
    ],

    "Latitude": [
        27.7172,
        28.2096,
        27.5291,
        27.6792,
        26.8125
    ],

    "Longitude": [
        85.3240,
        83.9856,
        84.3542,
        83.5070,
        87.2834
    ],

    "Description": [
        "Capital city of Nepal",
        "Popular tourism destination",
        "Known for Chitwan National Park",
        "Birthplace of Gautama Buddha",
        "A city in eastern Nepal"
    ]
}

df = pd.DataFrame(locations)

print("Location Dataset")
print(df)

# ------------------------------------------------------------
# 2. Creating a Base Map
# ------------------------------------------------------------

nepal_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7
)

# ------------------------------------------------------------
# 3. Adding a Simple Marker
# ------------------------------------------------------------

folium.Marker(
    location=[27.7172, 85.3240],
    popup="Kathmandu",
    tooltip="Click to explore Kathmandu"
).add_to(nepal_map)

# popup appears when a marker is clicked.
# tooltip appears when the user hovers over a marker.

nepal_map.save("02_simple_marker_map.html")

# ------------------------------------------------------------
# 4. Adding Markers using a DataFrame
# ------------------------------------------------------------

city_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7
)

for _, row in df.iterrows():

    folium.Marker(
        location=[row["Latitude"], row["Longitude"]],
        popup=f"""
        <b>{row['City']}</b><br>
        {row['Description']}
        """,
        tooltip=row["City"]
    ).add_to(city_map)

city_map.save("02_nepal_cities_map.html")

# ------------------------------------------------------------
# 5. Customizing Marker Icons
# ------------------------------------------------------------

icon_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7
)

folium.Marker(
    location=[27.7172, 85.3240],
    popup="Kathmandu",
    tooltip="Capital City",
    icon=folium.Icon(
        color="red",
        icon="info-sign"
    )
).add_to(icon_map)

folium.Marker(
    location=[28.2096, 83.9856],
    popup="Pokhara",
    tooltip="Tourism City",
    icon=folium.Icon(
        color="green",
        icon="cloud"
    )
).add_to(icon_map)

icon_map.save("02_custom_markers_map.html")

# ------------------------------------------------------------
# 6. Using Marker Clusters
# ------------------------------------------------------------

cluster_map = folium.Map(
    location=[28.3949, 84.1240],
    zoom_start=7
)

# MarkerCluster groups nearby markers together.
# It is especially useful when displaying many locations.

marker_cluster = MarkerCluster().add_to(cluster_map)

for _, row in df.iterrows():

    folium.Marker(
        location=[row["Latitude"], row["Longitude"]],
        popup=row["City"],
        tooltip=row["Description"]
    ).add_to(marker_cluster)

cluster_map.save("02_marker_cluster_map.html")

# ------------------------------------------------------------
# END OF MAPS WITH MARKERS
# ============================================================
