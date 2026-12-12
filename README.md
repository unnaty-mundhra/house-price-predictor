# House Price Predictor

A machine learning web app that predicts the median house value of a neighbourhood from census data. I compared three regression models, tuned the best one, and deployed it as an interactive app.

**Live demo:** https://house-price-predictor-gx6c4fljlxbtc25rmk4haz.streamlit.app/

<img width="956" height="760" alt="image" src="https://github.com/user-attachments/assets/fa90e146-ad7e-4d56-b323-e285ff91d17e" />


## Problem

Given the characteristics of a neighbourhood (income, house age, rooms, location, etc.), predict the median house value. This is a supervised regression problem.

## Dataset

[California Housing dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html) from scikit-learn (1990 US census): about 20,640 rows, 8 features.

| Feature | Description |
|---|---|
| MedInc | Median household income (in units of $10,000) |
| HouseAge | Median age of houses in the block group |
| AveRooms | Average rooms per household |
| AveBedrms | Average bedrooms per household |
| Population | Population of the block group |
| AveOccup | Average people per household |
| Latitude | Latitude of the block group |
| Longitude | Longitude of the block group |

**Target:** `MedHouseVal`, the median house value in units of $100,000.

## Approach

1. **Exploratory data analysis:** checked for missing values, plotted a correlation heatmap, and looked at feature relationships.
2. **Train/test split:** 80/20 split with a fixed random seed.
3. **Baseline and comparison:** trained Linear Regression, Random Forest, and XGBoost.
4. **Hyperparameter tuning:** used GridSearchCV (3-fold) on the best model.
5. **Feature importance:** identified which features drive predictions the most.
6. **Deployment:** saved the model with joblib and built a Streamlit app, hosted on Streamlit Community Cloud.

## Results

| Model | RMSE | R² |
|---|---|---|
| Linear Regression | XX | XX |
| Random Forest | XX | XX |
| XGBoost | XX | XX |
| XGBoost (tuned) | XX | XX |

**Key observations**
- Median income is the strongest predictor of house value. *(replace with what your feature importance plot showed)*
- Location (latitude and longitude) also has a large effect on price.
- Tree-based models performed better than Linear Regression because they capture non-linear relationships.

## Tech stack

Python, pandas, NumPy, scikit-learn, XGBoost, Matplotlib, Seaborn, Streamlit

## Run locally

```bash
git clone https://github.com/unnaty-mundhra/house-price-predictor.git
cd house-price-predictor
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Project structure

```
house-price-predictor/
├── app.py              # Streamlit web app
├── notebook.ipynb      # EDA, model training and tuning
├── model.pkl           # Trained XGBoost model
├── requirements.txt    # Dependencies
└── README.md
```

## Limitations and future work

- The data is from 1990 California, so predicted values do not match current prices.
- The model predicts the median value of a neighbourhood, not the price of a single house.
- Next step: repeat the project with the Bengaluru house price dataset, including data cleaning and location-based features.

## Author

Unnaty Mundhra
[GitHub](https://github.com/unnaty-mundhra)
