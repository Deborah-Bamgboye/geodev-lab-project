# Week 12: Rasters with Rasterio
## what this folder contains
### Raster Analysis Scripts

Landsat NDVI workflow for Lagos Mainland: inspect, compute, clip, and summarise.

### Scripts

| File | Description |
|------|-------------|
| `read_value.py` | Read a single pixel value from a raster |
| `pixel_coords.py` | Convert between pixel row/col and map coordinates |
| `inspect_raster.py` | Print raster metadata (CRS, shape, dtype, nodata) |
| `ndvi.py` | First-pass NDVI computation |
| `sample_points.py` | Sample raster values at point locations |
| `clip_raster.py` | Clip a raster to a vector boundary |
| `reproject_raster.py` | Reproject a raster to a different CRS |
| `zonal_stats.py` | Zonal statistics per polygon |
| `plot_raster.py` | Plot a raster with matplotlib |
| `my_inspect.py` | Rewritten raster inspection script |
| `my_index.py` | NDVI pipeline: compute, clip to wards, plot map |
| `my_zonal.py` | Per-ward zonal statistics (writes `output.csv`) |

### Outputs

| File | Description |
|------|-------------|
| `ndvi_map.png` | Earlier NDVI map |
| `my_map.png` | Current NDVI map, clipped to wards |
| `output.csv` | Zonal statistics table |

### Workflow

1. `my_inspect.py`: check the Landsat bands
2. `my_index.py`: compute NDVI, clip to wards, save the map
3. `my_zonal.py`: export per-ward stats to CSV
## How to run it
From the repository root:
uv run month-03/week-12/clip_dissolve.py

## Scene and date used
So I made use of Landsat 9, Level-2 science product, path 191 row 056, acquired 12th November 2026, Tier 1 scenes 

## What I found
- There high vegetation index in merely a few spots in Lagos Mainland and I think the cloud cover was quite minimal as it was taken in the dry season.
- zonal results suggests a wide spread variance in the mean elevation of each wards with peaks in Harvey ward. ,




