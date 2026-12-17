
import os
import time
import random
import datetime
import requests

ORION = os.getenv("ORION_URL", "http://orion:1026")
INTERVAL = int(os.getenv("SIMULATOR_INTERVAL_SECONDS", "15"))

SENSOR_ID = "urn:ngsi-ld:AirQualityObserved:UFRN:Central:Sensor01"

CTX = "https://uri.etsi.org/ngsi-ld/v1/ngsi-ld-core-context.jsonld"

HEADERS = {
    "Content-Type": "application/ld+json",
    "Accept": "application/ld+json"
}


def prop(value, unit=None):
    attribute = {
        "type": "Property",
        "value": value
    }

    if unit:
        attribute["unitCode"] = unit

    return attribute


def timestamp():
    return datetime.datetime.now(
        datetime.timezone.utc
    ).isoformat().replace("+00:00", "Z")


def generate_reading():
    now = timestamp()

    pm25 = round(random.uniform(4, 48), 2)
    pm10 = round(random.uniform(10, 85), 2)
    co = round(random.uniform(0.1, 1.2), 2)
    no2 = round(random.uniform(5, 55), 2)
    o3 = round(random.uniform(5, 70), 2)

    attributes = {
        "name": prop("Sensor demonstrativo - Campus Central"),
        "pm25": prop(pm25, "GQ"),
        "pm10": prop(pm10, "GQ"),
        "co": prop(co, "GP"),
        "no2": prop(no2, "GQ"),
        "o3": prop(o3, "GQ"),
        "location": {
            "type": "GeoProperty",
            "value": {
                "type": "Point",
                "coordinates": [-35.2067, -5.8372]
            }
        }
    }

    # observedAt deve pertencer às propriedades observadas.
    for attribute in attributes.values():
        if attribute["type"] == "Property":
            attribute["observedAt"] = now

    return attributes, pm25, pm10


def create_entity(attributes):
    body = {
        "id": SENSOR_ID,
        "type": "AirQualityObserved",
        "@context": CTX,
        **attributes
    }

    return requests.post(
        f"{ORION}/ngsi-ld/v1/entities",
        json=body,
        headers=HEADERS,
        timeout=10
    )



def update_entity(attributes):
    body = {
        **attributes,
        "@context": CTX
    }

    return requests.patch(
        f"{ORION}/ngsi-ld/v1/entities/{SENSOR_ID}/attrs",
        json=body,
        headers=HEADERS,
        timeout=10
    )


def send():
    attributes, pm25, pm10 = generate_reading()

    # Primeiro tenta atualizar a entidade existente.
    response = update_entity(attributes)

    if response.status_code == 404:
        # Se não existir, cria a entidade.
        response = create_entity(attributes)

    if response.status_code not in (201, 204):
        print(
            f"Falha na leitura: {response.status_code} "
            f"{response.text}",
            flush=True
        )
        return

    print(
        f"Leitura enviada: PM2.5={pm25} µg/m³, "
        f"PM10={pm10} µg/m³",
        flush=True
    )


def wait_orion():
    for _ in range(60):
        try:
            response = requests.get(
                f"{ORION}/version",
                timeout=3
            )

            if response.ok:
                return

        except requests.RequestException:
            pass

        time.sleep(2)

    raise RuntimeError("Orion-LD não respondeu.")


if __name__ == "__main__":
    wait_orion()

    print("Simulador IoT iniciado.", flush=True)

    while True:
        try:
            send()
        except Exception as exc:
            print(f"Erro: {exc}", flush=True)

        time.sleep(INTERVAL)
