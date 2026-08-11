class CitizenReportingAgent:
    name="Citizen Flood Reporting Agent"
    def classify(self,description):
        t=description.lower()
        high=["knee-deep","entering","trapped","blocked","rising","danger"]
        medium=["waterlogging","slow traffic","flooded road"]
        sev="High" if any(x in t for x in high) else ("Medium" if any(x in t for x in medium) else "Low")
        return {"severity":sev,"category":"Waterlogging / drainage","recommended_action":"Dispatch inspection team" if sev=="High" else "Queue for monitoring"}
