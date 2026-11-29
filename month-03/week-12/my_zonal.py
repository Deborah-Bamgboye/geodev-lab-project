import geopandas as gpd

import numpy as np 
import rasterio
from rasterio.mask import mask

with rasterio.open("data/raw/n06_e003_1arc_v3.tif")as src:
    wards = gpd.read_file("data/processed/wards_utm31.gpkg", layer="wards_utm31").to_crs(src.crs)
    means = []
    for geom in wards.geometry:
        cells, _=mask(src, [geom], crop= True, filled = False)
        means.append(float(cells.mean()))

wards["mean_elevation_m"] = np.round(means, 1)

print(wards[["wardname", "mean_elevation_m"]])
wards[["wardname", "mean_elevation_m"]].to_csv("month-03/week-12/output.csv", index=False)
print("Saved to output.csv")
                                    