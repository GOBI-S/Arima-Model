import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
import seaborn as sns
#loading the dataset
file_path = 'monkeypox.csv'
death_data = pd.read_csv(file_path)
#data cleaning
death_data_cleaned = death_data.dropna(subset=['total_deaths'])
death_data_cleaned['date'] = pd.to_datetime(death_data_cleaned['date'])
death_data_cleaned = death_data_cleaned.sort_values('date').reset_index(drop=True)
#ARIMA model
death_series = death_data_cleaned['total_deaths']
model_arima = ARIMA(death_series, order=(5, 1, 0))
model_fit = model_arima.fit()
#forecast for the next year
forecast_steps = 365
forecast_df = model_fit.get_forecast(steps=forecast_steps).summary_frame(alpha=0.05)
forecast = forecast_df['mean']
conf_int = forecast_df[['mean_ci_lower', 'mean_ci_upper']]
#Generate future dates for the forecast
future_dates = pd.date_range(death_data_cleaned['date'].max() + pd.Timedelta(days=1), periods=forecast_steps, freq='D')
plt.figure(figsize=(12, 6))
#Deaths from data set Bar Plot
plt.subplot(2, 1, 1)
plt.bar(death_data_cleaned['date'], death_series, color='skyblue', width=10)
plt.title('Historical Total Deaths (Bar Plot)')
plt.xlabel('Date')
plt.ylabel('Total Deaths')
#finded deaths for next year-Line Plot with Confidence Intervals
plt.subplot(2, 1, 2)
plt.plot(future_dates, forecast, label='Forecasted Deaths', color='red', linewidth=2)
plt.fill_between(future_dates, conf_int['mean_ci_lower'], conf_int['mean_ci_upper'], color='pink', alpha=0.3, label='95% Confidence Interval')
plt.title('Total Deaths Forecast for Next Year')
plt.xlabel('Date')
plt.ylabel('Total Deaths')
plt.legend()
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
forecast_results = pd.DataFrame({'Date': future_dates, 'Forecasted Deaths': forecast})
print(forecast_results)