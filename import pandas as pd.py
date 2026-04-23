import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine, text
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
my_pass = '12345'
project_db = 'housing_project'
folder = os.path.dirname(os.path.abspath(__file__))
csv_file = os.path.join(folder, 'housing.csv')
print("loading the csv.")
try:
    raw_data = pd.read_csv(csv_file)
    print(f"Found {raw_data.shape[0]}.")
except FileNotFoundError:
    print("Could not find")
    exit()
raw_data['total_bedrooms'] = raw_data['total_bedrooms'].fillna(raw_data['total_bedrooms'].median())
data_prepped = pd.get_dummies(raw_data, columns=['ocean_proximity'], drop_first=True)
X = data_prepped.drop('median_house_value', axis=1)
y = data_prepped['median_house_value']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
norm = StandardScaler()
X_train_scaled = norm.fit_transform(X_train)
X_test_scaled = norm.transform(X_test)
print("Random Forest model.")
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train_scaled, y_train)
preds = rf.predict(X_test_scaled)
print("\nModel Performance")
rmse = np.sqrt(mean_squared_error(y_test, preds))
mae = mean_absolute_error(y_test, preds)
mspe = np.mean(np.square((y_test - preds) / y_test))
print(f"RMSE: ${rmse:,.2f}")
print(f"MAE: ${mae:,.2f}")
print(f"MSPE: {mspe:.4f}")
stats_df = pd.DataFrame({
    'Metric': ['RMSE', 'MAE', 'MSPE'],
    'Score': [rmse, mae, mspe]
})
try:
    url = f'mysql+pymysql://root:{my_pass}@localhost'
    engine = create_engine(url)
    with engine.connect() as ctx:
        ctx.execute(text(f"CREATE DATABASE IF NOT EXISTS {project_db}"))
        ctx.commit()
    db_engine = create_engine(f"{url}/{project_db}")
    stats_df.to_sql('model_performance_metrics', db_engine, if_exists='replace', index=False)
    final_output = raw_data.loc[X_test.index].copy()
    final_output['predicted_price'] = preds
    final_output.to_sql('final_prediction_results', db_engine, if_exists='replace', index=False)
    print("complete")
except Exception as error:
    print(f"Database {error}")
print("\nDone.")