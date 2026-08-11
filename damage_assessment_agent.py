class DamageAssessmentAgent:
    name="Post-Disaster Damage Assessment Agent"
    def run(self,city,zone,description):
        t=description.lower()
        water="High" if any(x in t for x in ["knee-deep","entering","submerged","rising"]) else "Moderate"
        infra="High" if any(x in t for x in ["road","drain","bridge","blocked"]) else "Moderate"
        urgency="Immediate" if water=="High" or infra=="High" else "Within 24 hours"
        return {"city":city,"zone":zone,"water_impact":water,"infrastructure_impact":infra,"response_priority":urgency,"note":"Preliminary AI-assisted assessment; field verification required."}
