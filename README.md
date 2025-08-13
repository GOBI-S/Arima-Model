# 🦠 Monkeypox Total Deaths Forecast (ARIMA Model)

This project uses an **ARIMA time-series model** to forecast total deaths for the next year based on historical Monkeypox data.

The analysis includes:
- Data cleaning and preprocessing
- ARIMA model fitting (`statsmodels`)
- Forecast generation for the next 365 days
- Visualization of historical data and forecast with confidence intervals

---

## 📂 Project Structure

monkeypox-arima-forecast/
│── env/ # Python virtual environment (not in repo)
│── monkeypox.csv # Dataset (not in repo, ignored in .gitignore)
│── requirements.txt # Required Python packages
│── README.md # Project description & instructions

- Python 3.8+  
- Virtual environment (`venv`)
- pandas
- statsmodels 
- notebook
- matplotlib
- seaborn

Create & Activate Virtual Environment

# Create virtual environment
python -m venv env

# Activate it
# Windows:
env\Scripts\activate

# Mac/Linux:
source env/bin/activate

 Install Dependencies

pip install -r requirements.txt

Run the Project

python analysis.py

Deactivate Environment (When Done)

deactivate
 

