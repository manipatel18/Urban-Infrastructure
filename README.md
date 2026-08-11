# FloodGuard AI
Smart Urban Flooding & Drainage Management System for Ahmedabad & Surat.

## Stack
IBM Bob + IBM Granite via IBM watsonx.ai + IBM Cloud + Python + Streamlit.

## Agents
1. Flood Risk Prediction
2. Drainage Maintenance Scheduling
3. Real-Time Civic Response Coordination
4. Citizen Flood Reporting
5. Urban Resilience Dashboard
6. Post-Disaster Damage Assessment

## Run
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
streamlit run app/app.py
```

The application works in DEMO MODE without IBM credentials. For live Granite, configure the variables in `.env`.

## Safety
All included CSV data is synthetic competition-demo data. AI output is decision support and requires municipal/field verification.
