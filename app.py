import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))

import pandas as pd
import streamlit as st
from app.agents.flood_risk_agent import FloodRiskAgent
from app.agents.drainage_agent import DrainageMaintenanceAgent
from app.agents.civic_response_agent import CivicResponseAgent
from app.agents.citizen_report_agent import CitizenReportingAgent
from app.agents.dashboard_agent import UrbanResilienceDashboardAgent
from app.agents.damage_assessment_agent import DamageAssessmentAgent
from app.services.granite_client import GraniteClient

st.set_page_config(page_title="FloodGuard AI",page_icon="🌧️",layout="wide")
@st.cache_data
def load():
    b=ROOT/"app"/"data"
    return (pd.read_csv(b/"flood_zones.csv"),pd.read_csv(b/"drainage_assets.csv"),pd.read_csv(b/"citizen_reports.csv"))
zones,drains,reports=load()
st.title("🌧️ FloodGuard AI")
st.caption("Smart Urban Flooding & Drainage Management • Ahmedabad & Surat")
st.info("Competition prototype. CSV data is synthetic; recommendations require human/municipal verification.")
city=st.sidebar.selectbox("Select city",["Ahmedabad","Surat"])
z=zones[zones.city==city].copy(); d=drains[drains.city==city].copy(); rep=reports[reports.city==city].copy()
risk=FloodRiskAgent().run(z); maint=DrainageMaintenanceAgent().run(d)
summary=UrbanResilienceDashboardAgent().summarize(risk,maint,rep)
c1,c2,c3,c4=st.columns(4)
c1.metric("🔴 Critical zones",summary["critical_zones"]); c2.metric("🟠 High-risk zones",summary["high_zones"])
c3.metric("🔧 Urgent drains",summary["urgent_drains"]); c4.metric("📱 Active reports",summary["active_reports"])
t1,t2,t3,t4,t5=st.tabs(["🌧️ Flood Risk","🔧 Drainage","🚨 Civic Response","📱 Citizen Reports","🧠 Granite Assistant"])
with t1:
    st.subheader("Flood Risk Prediction Agent")
    st.dataframe(risk[["city","zone","rainfall_mm_24h","drainage_capacity_pct","blockage_pct","risk_score","risk_level"]],use_container_width=True)
    st.bar_chart(risk.set_index("zone")["risk_score"])
with t2:
    st.subheader("Drainage Maintenance Scheduling Agent")
    st.dataframe(maint[["drain_id","zone","age_years","capacity_pct","blockage_pct","last_cleaned_days","maintenance_priority","priority","recommended_days"]],use_container_width=True)
with t3:
    st.subheader("Real-Time Civic Response Coordination Agent")
    for a in CivicResponseAgent().run(risk,rep):
        st.warning(f"**{a['zone']} — {a['risk']} ({a['score']})**\n\n{a['action']}")
with t4:
    st.subheader("Citizen Flood Reporting Agent")
    st.dataframe(rep,use_container_width=True)
    with st.form("report"):
        zone=st.selectbox("Zone",list(z.zone)); desc=st.text_area("Describe the flooding")
        ok=st.form_submit_button("Analyze report")
    if ok: st.success(f"Severity: {CitizenReportingAgent().classify(desc)['severity']}"); st.write(CitizenReportingAgent().classify(desc))
    st.subheader("Post-Disaster Damage Assessment")
    az=st.selectbox("Assessment zone",list(z.zone),key="az"); at=st.text_area("Incident description",key="at")
    if st.button("Run damage assessment"): st.json(DamageAssessmentAgent().run(city,az,at))
with t5:
    st.subheader("IBM Granite / watsonx.ai Assistant")
    client=GraniteClient()
    st.success("IBM Granite integration configured.") if client.configured else st.warning("DEMO MODE — configure IBM Cloud/watsonx.ai variables for live Granite.")
    if st.button("Generate city operational brief"):
        top=risk.head(5)[["zone","risk_score","risk_level"]].to_dict("records")
        actions=CivicResponseAgent().run(risk,rep)
        st.write(client.city_brief(city,top,actions))
st.divider()
st.caption("FloodGuard AI • IBM Bob + IBM Granite + IBM Cloud")
