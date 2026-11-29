import numpy as np
import geopandas as gpd
import matplotlib.pyplot as plt
import rasterio

from rasterio.mask import mask
folder = "data/raw/landsat/"
scene = "LC09_L2SP_191056_20261112_20261114_02_T1"
with rasterio.open(folder + scene + "_SR_B4.TIF")as src:
    red_raw = src.read(1).astype("float32")
    profile = src.profile

with rasterio.open(folder + scene + "_SR_B5.TIF") as src:
    nir_raw = src.read(1).astype("float32")

valid = (red_raw > 0)& (nir_raw > 0)
red = red_raw * 0.0000275 -0.2
nir = nir_raw * 0.0000275 - 0.2

ndvi = np.full(red.shape, -9999, dtype = "float32")
total = nir + red
ok = valid & (total != 0)
ndvi[ok]= ((nir[ok]- red[ok])/ total[ok])
low = round(float(ndvi[ok].min()), 3)
high = round(float(ndvi[ok].max()), 3)
print("NDVI range:", low, "to", high)
print("Mean NDVI:", round(float(ndvi[ok].mean()), 3))

profile.update(dtype="float32", nodata=-9999, count=1)
with rasterio.open("data/processed/my_ndvi.tif", "w", **profile) as dst:
    dst.write(ndvi, 1)
print("Saved data/processed/my_ndvi.tif")

wards = gpd.read_file("data/processed/wards_utm31.gpkg", layer="wards_utm31")

with rasterio.open("data/processed/my_ndvi.tif") as src:
    wards = wards.to_crs(src.crs) 
    study_area = wards.dissolve() 
    clipped, transform = mask(src, study_area.geometry, crop=True, nodata=-9999)
    meta = src.meta.copy()

meta.update(height=clipped.shape[1], width=clipped.shape[2],
            transform=transform, nodata=-9999)

with rasterio.open("data/processed/ndvi_wards.tif", "w", **meta) as dst:
    dst.write(clipped)


print("Clipped succesfully")
with rasterio.open("data/processed/ndvi_wards.tif") as src:
    ndvi_plot = src.read(1, masked= True)
fig,ax = plt.subplots(figsize = (7, 8))
image = ax.imshow(ndvi_plot, cmap = "RdYlGn", vmin = -0.2, vmax = 0.9)
fig.colorbar(image, ax=ax, label = "NDVI")
ax.set_title("Vegetation index in Lagos Mainland")
ax.set_axis_off()
fig.savefig("month-03/week-12/my_map.png", dpi=150, bbox_inches="tight")
print("Saved my_map.png")