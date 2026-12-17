
# Plano de validação e roteiro de demonstração

## Critérios de aceite

| ID | Teste | Resultado esperado |
|---|---|---|
| V01 | `docker compose ps` | Serviços principais em execução. |
| V02 | `GET http://localhost:1026/version` | Orion-LD responde. |
| V03 | `GET /ngsi-ld/v1/entities?type=AirQualityObserved` | Entidade de qualidade do ar aparece. |
| V04 | Aguardar alguns ciclos | Simulador registra novas medições nos logs. |
| V05 | Subscription Orion → QuantumLeap | Subscription criada e notificações encaminhadas. |
| V06 | CrateDB Admin | Tabelas históricas aparecem após notificações válidas. |
| V07 | Grafana | Dashboard provisionado abre. |
| V08 | `GET http://localhost:8088/analysis/current` | GE responde com estado da camada histórica. |

## Roteiro de vídeo (3–5 minutos)

1. Apresentar o problema e o recorte: qualidade do ar no Campus Central da UFRN.
2. Mostrar a pasta do repositório e o `docker-compose.yml`.
3. Executar `docker compose up -d --build`.
4. Mostrar os containers no Docker Desktop.
5. Executar `docker compose run --rm bootstrap`.
6. Consultar entidades pelo Postman ou navegador/cURL.
7. Mostrar os logs do simulador.
8. Abrir Grafana e CrateDB Admin.
9. Abrir `/docs` da GE de análise.
10. Encerrar explicando as limitações: dados sintéticos, segurança ainda não ativada e fontes externas previstas como evolução.

## Evidências a capturar

- Docker Desktop com os containers.
- Resposta JSON de Orion-LD com AirQualityObserved.
- Logs com valores PM2.5 e PM10.
- Subscription cadastrada.
- Tabelas no CrateDB após ingestão.
- Dashboard Grafana.
- Resposta da GE.
