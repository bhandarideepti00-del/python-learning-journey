
# ============================================================
# MODULE 5: MAPS AND GEOSPATIAL VISUALIZATION
# TOPIC 3: CHOROPLETH MAPS
# ============================================================

import folium
import pandas as pd

# ------------------------------------------------------------
# 1. Creating a Sample Dataset
# ------------------------------------------------------------

# Five fictional regions and their population values.
# These values are illustrative, not real statistics.

data = {
    "region": [
        "North",
        "South",
        "East",
        "West",
        "Central"
    ],

    "population": [
        500000,
        800000,
        300000,
        600000,
        1000000
    ]
}

df = pd.DataFrame(data)

print("Regional Population Dataset")
print(df)

# ------------------------------------------------------------
# 2. Creating GeoJSON Geographical Boundaries
# ------------------------------------------------------------

# GeoJSON represents geographical features.
# Each feature below is a rectangular polygon.
# Coordinates follow GeoJSON order: [longitude, latitude].

regions = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "properties": {"name": "North"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [84.0, 28.5],
                    [85.0, 28.5],
                    [85.0, 29.0],
                    [84.0, 29.0],
                    [84.0, 28.5]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "South"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [84.0, 27.5],
                    [85.0, 27.5],
                    [85.0, 28.0],
                    [84.0, 28.0],
                    [84.0, 27.5]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "East"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [85.0, 28.0],
                    [86.0, 28.0],
                    [86.0, 28.5],
                    [85.0, 28.5],
                    [85.0, 28.0]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "West"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [83.0, 28.0],
                    [84.0, 28.0],
                    [84.0, 28.5],
                    [83.0, 28.5],
                    [83.0, 28.0]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Central"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [84.0, 28.0],
                    [85.0, 28.0],
                    [85.0, 28.5],
                    [84.0, 28.5],
                    [84.0, 28.0]
                ]]
            }
        }
    ]
}

# ------------------------------------------------------------
# 3. Creating a Base Map
# ------------------------------------------------------------

choropleth_map = folium.Map(
    location=[28.25, 84.5],
    zoom_start=7
)

# ------------------------------------------------------------
# 4. Creating a Choropleth Map
# ------------------------------------------------------------

folium.Choropleth(
    geo_data=regions,
    data=df,
    columns=["region", "population"],
    key_on="feature.properties.name",
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Population by Region"
).add_to(choropleth_map)

# geo_data provides geographical boundaries.
# data provides numerical values.
# columns identifies the region and its value.
# key_on connects GeoJSON region names to DataFrame names.
# fill_color determines the color scale.

# ------------------------------------------------------------
# 5. Adding Region Names and Population Values
# ------------------------------------------------------------

folium.GeoJson(
    regions,
    name="Region Information",
    tooltip=folium.GeoJsonTooltip(
        fields=["name"],
        aliases=["Region:"]
    )
).add_to(choropleth_map)

# ------------------------------------------------------------
# 6. Adding Layer Control
# ------------------------------------------------------------

folium.LayerControl().add_to(choropleth_map)

# ------------------------------------------------------------
# 7. Saving the Choropleth Map
# ------------------------------------------------------------

choropleth_map.save("03_choropleth_map.html")

print("\nChoropleth map saved successfully!")

# ------------------------------------------------------------
# END OF CHOROPLETH MAPS
# ============================================================
