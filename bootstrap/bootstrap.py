
import os, time, requests

ORION = os.getenv("ORION_URL", "http://localhost:1026")
QL = os.getenv("QUANTUMLEAP_URL", "http://localhost:8668")
H = {"Content-Type": "application/ld+json", "Accept": "application/ld+json"}
CTX = "https://uri.etsi.org/ngsi-ld/v1/ngsi-ld-core-context.jsonld"
BASE = "urn:ngsi-ld:"

def wait(url):
    for _ in range(60):
        try:
            if requests.get(url, timeout=3).ok: return
        except requests.RequestException: pass
        time.sleep(2)
    raise RuntimeError(f"Serviço indisponível: {url}")

def create(entity):
    r = requests.post(f"{ORION}/ngsi-ld/v1/entities", json=entity, headers=H)
    if r.status_code not in (201, 409):
        raise RuntimeError(f"Criação falhou ({r.status_code}): {r.text}")
    print("Entidade pronta:", entity["id"])

def prop(v):
    return {"type":"Property","value":v}

if __name__ == "__main__":
    wait(f"{ORION}/version")
    wait(f"{QL}/version")
    create({
      "id": BASE+"AirQualityObserved:UFRN:Central:Sensor01",
      "type":"AirQualityObserved", "@context":CTX,
      "name":prop("Sensor demonstrativo - Campus Central"),
      "pm25":prop(12.0), "pm10":prop(22.0), "co":prop(0.3),
      "no2":prop(14.0), "o3":prop(21.0),
      "location":{"type":"GeoProperty","value":{"type":"Point","coordinates":[-35.2067,-5.8372]}}
    })
    create({
      "id": BASE+"WeatherObserved:UFRN:Central:Weather01",
      "type":"WeatherObserved", "@context":CTX,
      "temperature":prop(29.0), "relativeHumidity":prop(72),
      "windSpeed":prop(2.1)
    })
    create({
      "id": BASE+"Device:UFRN:Central:Sensor01",
      "type":"Device", "@context":CTX,
      "name":prop("Estação IoT demonstrativa"),
      "category":prop(["sensor"]), "controlledProperty":prop(["airQuality","temperature","humidity"]),
      "batteryLevel":prop(100), "status":prop("ativo")
    })
    # QuantumLeap documenta a integração por subscription NGSIv2.
    # Orion-LD também disponibiliza a API de compatibilidade NGSIv2.
    subscription = {
      "description": "Historico de qualidade do ar - UFRN",
      "subject": {
        "entities": [{"idPattern": ".*", "type": "AirQualityObserved"}],
        "condition": {"attrs": ["pm25", "pm10", "co", "no2", "o3"]}
      },
      "notification": {
        "http": {"url": f"{QL}/v2/notify"},
        "attrs": ["pm25", "pm10", "co", "no2", "o3"],
        "metadata": ["dateCreated", "dateModified"]
      },
      "throttling": 5
    }
    r = requests.post(f"{ORION}/v2/subscriptions", json=subscription,
                      headers={"Content-Type":"application/json", "Accept":"application/json"})
    if r.status_code not in (201, 409):
        print("Aviso: subscription não criada:", r.status_code, r.text)
    else:
        print("Subscription Orion-LD → QuantumLeap configurada.")
    print("Bootstrap concluído.")
