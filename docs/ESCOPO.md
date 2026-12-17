
# Documento de escopo — Qualidade do Ar na UFRN

## Problema

A qualidade do ar pode variar entre áreas de circulação, vias próximas, estacionamentos e espaços arborizados. Sem uma visão integrada das medições, torna-se difícil acompanhar variações e produzir informações úteis para a comunidade universitária.

## Objetivo geral

Validar uma arquitetura capaz de receber dados ambientais dinâmicos, padronizá-los por meio de NGSI-LD, armazenar o estado atual e o histórico e disponibilizar indicadores para consulta.

## Recorte da prova de conceito

- Local de referência: Campus Central da UFRN, em Natal/RN.
- Fonte inicial: simulador de sensores IoT com dados artificiais.
- Variáveis: PM2.5, PM10, CO, NO2, O3, temperatura, umidade e vento.
- Entidades: AirQualityObserved, WeatherObserved e Device.
- Consumidores: Grafana e serviço demonstrativo de análise.
- Execução: Docker Desktop em ambiente local.

## Fora do escopo nesta versão

- Instalação física de sensores.
- Garantia de calibração ou conformidade metrológica.
- Coleta automatizada de redes sociais ou portais externos.
- Emissão de alertas oficiais de saúde.
- Implantação em produção ou exposição pública.

## Evolução prevista

1. Substituir ou complementar o simulador por sensores reais.
2. Integrar conjuntos de dados abertos governamentais com licença e atualização verificadas.
3. Avaliar fontes públicas de redes sociais, com análise jurídica e de privacidade.
4. Configurar autenticação e autorização efetivas com Keyrock e Wilma.
5. Desenvolver consultas históricas, alertas e integração com LLM usando dados validados.
