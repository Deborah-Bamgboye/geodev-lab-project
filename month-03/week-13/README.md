# Week 13: Automating batch GIS jobs

## What this folder contains
- batch_convert.py: reference script that converts facility CSVs into GeoPackages of points
- batch_run.log: log from running batch_convert.py
- batch_summary.csv: per-file results from batch_convert.py
- my_batch.py: my own script that reprojects every .gpkg in data/raw to EPSG:32631 and saves the results as GeoPackages
- my_batch_run.log: log from running my_batch.py
- my_batch_summary.csv: per-file results from my_batch.py (file, status, features)
- paths_demo.py: demo of working with file paths

## How to run it
From the repository root:
uv run month-03/week-13/my_batch.py

## What I found


## What went wrong and how I fixed it
