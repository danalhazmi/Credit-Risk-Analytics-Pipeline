import sys,json,unittest
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from train import make_data, score_case, risk_band
from fastapi.testclient import TestClient
from server import app
BUNDLE=json.loads((ROOT/'static/research.json').read_text())
class ResearchTests(unittest.TestCase):
    def test_synthetic_reproducibility(self):
        a,b=make_data(25),make_data(25)
        self.assertTrue(a.equals(b))
        self.assertEqual(len(make_data()),5000)
    def test_split_and_metrics(self):
        self.assertEqual(BUNDLE['dataset']['train']+BUNDLE['dataset']['holdout'],5000)
        self.assertEqual(len(BUNDLE['rows']),1250)
        for m in BUNDLE['results']:
            self.assertEqual(sum(sum(r) for r in m['confusion']),1250)
            self.assertGreaterEqual(m['auc'],.5)
            self.assertLessEqual(m['auc'],1)
    def test_exported_model_all_holdout(self):
        for row in BUNDLE['rows']:
            c=dict(zip(BUNDLE['fields'],row))
            s=score_case(BUNDLE['model'],c)
            self.assertAlmostEqual(s['probability'],c['probability'],places=5)
            self.assertAlmostEqual(s['dti'],c['dti'],places=5)
            self.assertEqual(risk_band(c['probability']),c['band'])
            self.assertAlmostEqual(s['base_log_odds']+sum(s['contributions']),s['log_odds'])
    def test_zero_rate_and_api(self):
        c=dict(annual_income=120000,principal=60000,monthly_obligations=1500,apr=0,term_months=24,credit_score=700,prior_late_payments=0)
        s=score_case(BUNDLE['model'],c)
        self.assertEqual(s['payment'],2500)
        self.assertAlmostEqual(s['dti'],.4)
        client=TestClient(app)
        self.assertEqual(client.get('/api/health').status_code,200)
        r=client.post('/api/simulate',json=c)
        self.assertEqual(r.status_code,200)
        self.assertAlmostEqual(r.json()['probability'],s['probability'])
        c['annual_income']=0
        self.assertEqual(client.post('/api/simulate',json=c).status_code,422)
        self.assertEqual(client.get('/').status_code,200)
if __name__=='__main__':unittest.main()
