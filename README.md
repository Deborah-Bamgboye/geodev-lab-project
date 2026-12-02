# geodev-lab-project
Which wards in Lagos Mainland local government area are more than 2 km from a health facility?
This project will be built over twelve months as part of GeoDev Lab Africa, Cohort One. See project-brief.md for the complete project brief
## Month 1
### Week One -
- [Project Brief](project-brief.md) containing source links for every dataset. 

### Week Two -
- [data notes](data-notes.md) describing downloaded data

### Week Three -
- Prepared data 
  - [wards](data/processed/wards_utm31.gpkg)
  - [health-facilities](data/processed/health-facilities_utm31.gpkg)
  - [roads](data/processed/highways_utm31.gpkg)
- [Quality checks](data-notes.md)

### Week Four -
- [Map image ](LagosMainlandMap.png)
- [month-1-summary.md](month-1-summary.md)

## Month 2: development environment and early python
### Week Five 
- set up Python, VS Code and terminal, hello.py runs.
confirmation in [week five screen shot](screenshots/week5.png)

### Week 6: 
- set up the project with uv and added pandas. [check.py](./check.py) prints the pandas version. [week six screen shot](screenshots/week6.png)

### Week 7:
- Update week 7 deliverables [analyse.py](./analyse.py) and week7.png and [wards.cvs](./wards.csv) [week seven screen shot](screenshots/week7.png)

### Week 8:
- Update week 8 deliverables [inspect_data.py](./inspect_data.py) and csv for ward data [week eight screen shot](screenshots/week8.png)
### Week 9: 
- Refactor the previous [inspect_data.py](./inspect_data.py) code into [summary.py](./summary.py). [week nine screen shot](screenshots/week9.png)

## Month 3: Geospatial Python and automation
### Week 10:
- GeoPandas, layers as tables

### Week 11:

### Week 12 :
Rasters. Computed index for Lagos Mainland and summaarised it per ward.

### Week 13 :
 Batch processing and automation. 
 - Had a demo in [paths_demo.py](./month-03/week-13/paths_demo.py) and made the batch automation script [batch_convert.py](./month-03/week-13/batch_convert.py). Runs recorded in [batch_run.log](./month-03/week-13/batch_run.log) and details are recorded in [batch_summary.csv](./month-03/week-13/batch_summary.csv)