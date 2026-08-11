import pandas as pd
from app.services.risk_engine import calculate_risk
from app.agents.drainage_agent import DrainageMaintenanceAgent
from app.agents.citizen_report_agent import CitizenReportingAgent

def test_risk():
    df=pd.DataFrame([{"city":"T","zone":"A","rainfall_mm_24h":120,"drainage_capacity_pct":60,"blockage_pct":50,"elevation_risk_pct":70,"historical_incidents":8}])
    out=calculate_risk(df)
    assert 0 <= out.iloc[0].risk_score <= 100

def test_maintenance():
    df=pd.DataFrame([{"city":"T","drain_id":"D1","zone":"A","age_years":15,"capacity_pct":60,"blockage_pct":50,"last_cleaned_days":100,"nearby_risk":80}])
    assert DrainageMaintenanceAgent().run(df).iloc[0].priority in {"Urgent","High","Medium","Routine"}

def test_report():
    assert CitizenReportingAgent().classify("water entering basement")["severity"]=="High"
