"""Optional local API. The static browser demo uses the identical exported logistic model."""
from pathlib import Path
import json
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from train import score_case
ROOT=Path(__file__).resolve().parent
bundle=json.loads((ROOT/'static/research.json').read_text())
app=FastAPI(title='CreditScope research prototype',version='1.0')
class Case(BaseModel):
    annual_income: float=Field(ge=35000,le=450000)
    principal: float=Field(ge=5000,le=300000)
    monthly_obligations: float=Field(ge=0,le=30000)
    apr: float=Field(ge=0,le=20)
    term_months: int=Field(ge=12,le=60)
    credit_score: float=Field(ge=480,le=850)
    prior_late_payments: int=Field(ge=0,le=5)
@app.get('/api/health')
def health(): return {'status':'ok','scope':'synthetic research only'}
@app.get('/api/model')
def model(): return bundle['model']
@app.post('/api/simulate')
def simulate(case:Case): return score_case(bundle['model'],case.model_dump())
app.mount('/',StaticFiles(directory=ROOT/'static',html=True),name='web')
