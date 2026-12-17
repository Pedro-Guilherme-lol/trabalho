
import os, requests
from fastapi import FastAPI

app = FastAPI(title="GE de Análise da Qualidade do Ar - UFRN",
              description="Demonstração de análise de indicadores históricos; não é aconselhamento de saúde.")
CRATE = f"http://{os.getenv('CRATE_HOST','localhost')}:{os.getenv('CRATE_PORT','4200')}"

@app.get("/health")
def health():
    return {"status":"ok", "component":"ge-analysis"}

@app.get("/analysis/current")
def current():
    # Consulta tolerante a diferenças de esquema: retorna orientação quando ainda não há tabela.
    sql = "SELECT table_name FROM information_schema.tables WHERE table_schema = 'doc'"
    try:
        tables = requests.post(CRATE + "/_sql", json={"stmt":sql}, timeout=5).json()
        names = [r[0] for r in tables.get("rows", [])]
        if not names:
            return {"status":"waiting_for_data",
                    "message":"Ainda não há tabela histórica no CrateDB. Aguarde notificações do QuantumLeap.",
                    "interpretation":"A GE está ativa, mas ainda não há série temporal para analisar."}
        return {"status":"history_available", "tables":names,
                "interpretation":"Há tabelas históricas disponíveis. A próxima etapa é selecionar a tabela de medições e calcular médias, máximos e tendências."}
    except Exception as e:
        return {"status":"crate_unavailable", "detail":str(e)}

@app.get("/")
def root():
    return {"service":"GE de análise da qualidade do ar", "docs":"/docs"}
