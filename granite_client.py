import os
import requests
from dotenv import load_dotenv
load_dotenv()

IAM_URL="https://iam.cloud.ibm.com/identity/token"

class GraniteClient:
    def __init__(self):
        self.api_key=os.getenv("IBM_CLOUD_API_KEY")
        self.base_url=os.getenv("WATSONX_URL","https://us-south.ml.cloud.ibm.com").rstrip("/")
        self.project_id=os.getenv("WATSONX_PROJECT_ID")
        self.model_id=os.getenv("GRANITE_MODEL_ID")
    @property
    def configured(self):
        return bool(self.api_key and self.project_id and self.model_id)
    def _token(self):
        r=requests.post(IAM_URL,headers={"Content-Type":"application/x-www-form-urlencoded"},
                        data={"grant_type":"urn:ibm:params:oauth:grant-type:apikey","apikey":self.api_key},timeout=30)
        r.raise_for_status()
        return r.json()["access_token"]
    def generate(self,prompt,max_new_tokens=350):
        if not self.configured:
            return "DEMO MODE: IBM Granite is not configured. Add IBM_CLOUD_API_KEY, WATSONX_PROJECT_ID and GRANITE_MODEL_ID to enable live Granite."
        token=self._token()
        url=f"{self.base_url}/ml/v1/text/generation?version=2024-03-14"
        payload={"model_id":self.model_id,"project_id":self.project_id,"input":prompt,
                 "parameters":{"decoding_method":"greedy","max_new_tokens":max_new_tokens,"min_new_tokens":1,"repetition_penalty":1.05}}
        r=requests.post(url,headers={"Authorization":f"Bearer {token}","Content-Type":"application/json","Accept":"application/json"},json=payload,timeout=60)
        r.raise_for_status()
        results=r.json().get("results",[])
        return results[0].get("generated_text","").strip() if results else "No generated response."
    def city_brief(self,city,risk_rows,actions):
        prompt=f"""You are the Urban Resilience Dashboard Agent for {city}.
Create a concise operational brief for municipal decision-makers.
Risk zones: {risk_rows}
Recommended actions: {actions}
Rules: do not invent measurements; separate observations from recommendations; use bullets; this is decision support, not an autonomous emergency command."""
        return self.generate(prompt)
