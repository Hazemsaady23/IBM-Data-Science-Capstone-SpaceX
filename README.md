# SpaceX Falcon 9 First-Stage Landing Prediction
IBM Data Science Professional Certificate – Applied Data Science Capstone

SpaceX prices a Falcon 9 launch at about $62M, against $165M+ from other providers, mostly because it reuses the first stage.
This project predicts whether the first stage will land, so a competitor (Space Y) can estimate the cost of a launch.

## Repository structure
| # | File | Content |
|---|------|---------|
| 1 | [notebooks/1_data_collection_api.ipynb](notebooks/1_data_collection_api.ipynb) | Data collection with the SpaceX REST API |
| 2 | [notebooks/2_web_scraping.ipynb](notebooks/2_web_scraping.ipynb) | Web scraping of Falcon 9 launch records from Wikipedia |
| 3 | [notebooks/3_data_wrangling.ipynb](notebooks/3_data_wrangling.ipynb) | Data wrangling and creation of the `Class` label |
| 4 | [notebooks/4_eda_sql.ipynb](notebooks/4_eda_sql.ipynb) | Exploratory data analysis with SQL (SQLite) |
| 5 | [notebooks/5_eda_dataviz.ipynb](notebooks/5_eda_dataviz.ipynb) | EDA with visualization and feature engineering |
| 6 | [notebooks/6_launch_site_folium.ipynb](notebooks/6_launch_site_folium.ipynb) | Interactive map of launch sites with Folium |
| 7 | [dashboard/spacex_dash_app.py](dashboard/spacex_dash_app.py) | Interactive dashboard with Plotly Dash |
| 8 | [notebooks/7_machine_learning_prediction.ipynb](notebooks/7_machine_learning_prediction.ipynb) | Classification models (LR, SVM, Decision Tree, KNN) |
| – | [report/Data Science Capstone Project Report.pdf](report/) | Final presentation |
| – | [data/](data/) | Datasets used and produced |

## Key results
- Landing success rose from 0% (2010–2013) to about 90% (2019).
- KSC LC-39A has the highest success rate of all sites (77%).
- ES-L1, GEO, HEO and SSO orbits had 100% success; GTO is the hardest.
- All four models reach 83.3% test accuracy; SVM has the best cross-validation score (86.3%).

## Run the dashboard
```bash
cd dashboard
pip install pandas dash plotly
python spacex_dash_app.py   # open http://127.0.0.1:8050
```

## Tools
Python, pandas, NumPy, requests, BeautifulSoup, SQLite, Matplotlib, Seaborn, Folium, Plotly Dash, scikit-learn.

## Author
Ahmed Ismail Abdrabo
