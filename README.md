# Real Estate Data Analysis — Miami-Dade County

Exploratory data analysis and machine learning on publicly available
real estate and permit data from Miami-Dade County, Florida.

## Overview

This repository contains data analysis notebooks exploring:

- **Permit activity trends** across Miami-Dade ZIP codes (2015–2024)
- **Property value correlation** with permit history and ADU development
- **Insurance cost modeling** — true cost of ownership vs. listed price
- **Flood zone impact analysis** on property values and transaction volume
- **ADU opportunity mapping** — identifying high-potential neighborhoods

## Notebooks

| Notebook | Description |
|---|---|
| `01_permit_trends.ipynb` | Permit volume, approval rates, and rejection patterns by ZIP |
| `02_true_cost_analysis.ipynb` | Hidden costs: insurance, HOA, flood, hurricane |
| `03_adu_opportunity_map.ipynb` | ADU-eligible properties by neighborhood |
| `04_flood_zone_impact.ipynb` | How flood zone designation affects price and insurance |
| `05_property_score_model.ipynb` | ML model: predicting property investment score |

## Data Sources

All data is publicly available:

- [Miami-Dade Building Department](https://www.miamidade.gov/building/) — Permit records
- [Miami-Dade Property Appraiser](https://www.miamidade.gov/pa/) — Property values & characteristics
- [FEMA Flood Map Service Center](https://msc.fema.gov/) — Flood zone designations
- [Florida Department of Insurance](https://www.floir.com/) — Insurance rate data
- [US Census Bureau](https://www.census.gov/) — Demographics & housing data

## Tech Stack

- Python 3.11
- Pandas / NumPy
- Scikit-learn
- Matplotlib / Seaborn / Plotly
- Geopandas (spatial analysis)
- Jupyter Notebook

## Installation

```bash
git clone https://github.com/bertanerguc/real-estate-data-analysis
cd real-estate-data-analysis
pip install -r requirements.txt
jupyter notebook
```

## Key Findings

### Permit Activity (2015–2024)
- Average first-submission rejection rate: **78–82%** across Miami-Dade
- ZIP codes with highest permit activity: 33139, 33140, 33141 (Miami Beach)
- ADU permits increased **340%** from 2019 to 2024 following Florida ADU law changes

### True Cost of Ownership
- Average gap between Zillow-listed costs and true monthly costs: **$1,200–$1,800/mo**
- Flood insurance adds **$3,400–$7,800/yr** in high-risk zones
- Hurricane coverage adds **$4,200–$9,600/yr** for coastal properties

### ADU Opportunity
- **23%** of Miami-Dade single-family properties are ADU-eligible
- Average value uplift from ADU addition: **$180,000–$280,000**
- Average ROI payback period: **6.2 years**

## License

MIT
