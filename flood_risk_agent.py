from app.services.risk_engine import calculate_risk
class FloodRiskAgent:
    name="Flood Risk Prediction Agent"
    def run(self, df): return calculate_risk(df)
