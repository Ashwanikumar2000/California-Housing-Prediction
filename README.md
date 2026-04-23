<<<<<<< HEAD
#  California Housing Price Prediction 

This project uses Machine Learning to predict median house values in California. It integrates **Python** for data processing/modeling and **MySQL** for structured data storage and reporting.

##  Overview
I built a predictive pipeline that:
1.  **Cleans** the dataset (handling missing values and encoding categorical data).
2.  **Trains** a Random Forest Regressor to understand pricing patterns.
3.  **Evaluates** the model using standard regression metrics.
4.  **Exports** the final results into a MySQL database for structured querying.

##  Model Performance
The model was tested on a 20% "unseen" data split with the following results:
- **RMSE:** $33,798.95 (Measures the standard deviation of residuals)
- **MAE:** $25,235.53 (Average absolute error in dollars)
- **MSPE:** 0.0743 (Mean squared percentage error)

##  Technology Stack
- **Language:** Python 3.x
- **Libraries:** Pandas, NumPy, Scikit-Learn, Seaborn, SQLAlchemy
- **Database:** MySQL Workbench
- **Model:** Random Forest Regressor

##  Project Files
- `main_script.py`: The core Python logic.
- `housing.csv`: Raw dataset.
- `final_prediction_results.csv`: Final output with actual vs. predicted prices.
- `correlation_plot.png`: Heatmap showing feature relationships.
=======
# California-Housing-Prediction
End-to-end Machine Learning pipeline using Random Forest to predict California housing prices, featuring a Python-to-MySQL database integration.
>>>>>>> 2e0559560a7e0feb0c8d3cb02a3fc023c2f1a541
