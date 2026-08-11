import pandas as pd
def calculate_risk(df):
    out=df.copy()
    rainfall=(out.rainfall_mm_24h/150*100).clip(0,100)
    drainage=100-out.drainage_capacity_pct
    blockage=out.blockage_pct
    elevation=out.elevation_risk_pct
    history=(out.historical_incidents/10*100).clip(0,100)
    out["risk_score"]=(.30*rainfall+.25*drainage+.20*blockage+.15*elevation+.10*history).round(1)
    out["risk_level"]=pd.cut(out.risk_score,[-1,35,60,75,101],labels=["Low","Moderate","High","Critical"])
    return out.sort_values("risk_score",ascending=False)
