"""Reproject every layer in a folder to your UTM zone and save them as GeoPackages
Run from the root of your repository:
    uv run month-03/week-13/batch_convert.py
"""
import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("data/raw/")
OUTPUT_FOLDER = Path("data/processed/reprojected")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
WORKING_CRS = "EPSG:32631"
OVERWRITE = False

LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)


def reproject_layer(layer_path):
    layer = gpd.read_file(layer_path)
    if layer.crs is None:
        raise ValueError("layer has no CRS defined, cannot reproject safely")
    return layer.to_crs(WORKING_CRS)


def process_one(layer_path):
    out_path = OUTPUT_FOLDER / f"{layer_path.stem}.gpkg"
    if out_path.exists() and not OVERWRITE:
        logging.info("Skipping %s, output already exists", layer_path.name)
        return {"file": layer_path.name, "status": "skipped", "features": None}
    layer = reproject_layer(layer_path)
    layer.to_file(out_path, layer=layer_path.stem, driver="GPKG")
    logging.info("Reprojected %s: %d features", layer_path.name, len(layer))
    return {"file": layer_path.name, "status": "done", "features": len(layer)}


def main():
    start = time.perf_counter()
    if not INPUT_FOLDER.exists():
        raise FileNotFoundError(f"input folder not found: {INPUT_FOLDER}")
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    results = []
    for layer_path in sorted(INPUT_FOLDER.glob("*.gpkg")):
        try:
            results.append(process_one(layer_path))
        except Exception as error:
            logging.error("failed on %s: %s", layer_path.name, error)
            results.append(
                {"file": layer_path.name, "status": "failed", "features": None}
            )

    summary = pd.DataFrame(results, columns=["file", "status", "features"])
    summary["features"] = summary["features"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print(summary)


if __name__ == "__main__":
    main()