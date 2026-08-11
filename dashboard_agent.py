class UrbanResilienceDashboardAgent:
    name="Urban Resilience Dashboard Agent"
    def summarize(self,risk_df,maintenance_df,reports_df):
        return {
            "critical_zones":int((risk_df.risk_level=="Critical").sum()),
            "high_zones":int((risk_df.risk_level=="High").sum()),
            "urgent_drains":int((maintenance_df.priority=="Urgent").sum()),
            "active_reports":int(reports_df.status.isin(["New","Assigned"]).sum())
        }
