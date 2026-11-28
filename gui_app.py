"""Desktop GUI launcher for Financial Forecast Analyzer."""

from finforensic_core.gui import launch
from finforensic_forecast_analyzer.forecast import analyze

if __name__ == "__main__":
    launch("Financial Forecast Analyzer", analyze, db_path="finforensic-forecast-analyzer-cases.db")
