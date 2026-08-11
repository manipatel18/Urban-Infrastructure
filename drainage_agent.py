class DrainageMaintenanceAgent:
    name="Drainage Maintenance Scheduling Agent"
    def run(self, df):
        out=df.copy()
        out["maintenance_priority"]=(.30*out.blockage_pct+.25*(100-out.capacity_pct)+.20*(out.last_cleaned_days.clip(0,180)/180*100)+.15*out.nearby_risk+.10*(out.age_years/20*100)).round(1)
        out["priority"]=out.maintenance_priority.apply(lambda x:"Urgent" if x>=70 else ("High" if x>=55 else ("Medium" if x>=40 else "Routine")))
        out["recommended_days"]=out.priority.map({"Urgent":1,"High":3,"Medium":7,"Routine":14})
        return out.sort_values("maintenance_priority",ascending=False)
