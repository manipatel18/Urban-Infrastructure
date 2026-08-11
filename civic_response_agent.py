class CivicResponseAgent:
    name="Real-Time Civic Response Coordination Agent"
    def run(self,risk_df,reports_df):
        actions=[]
        for _,r in risk_df.head(5).iterrows():
            level=str(r.risk_level)
            action=("Deploy rapid-response team; inspect drains; consider traffic diversion; issue public warning." if level=="Critical"
                    else "Inspect drainage network; stage pumps/barriers; increase traffic monitoring." if level=="High"
                    else "Monitor rainfall and water levels; keep response crew on standby.")
            actions.append({"city":r.city,"zone":r.zone,"risk":level,"score":r.risk_score,"action":action})
        active=int(reports_df.status.isin(["New","Assigned"]).sum())
        if active: actions.append({"city":"Multiple","zone":"Citizen reports","risk":"Operational","score":active,"action":f"Review {active} active citizen reports and assign field teams."})
        return actions
