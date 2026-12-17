
# Arquitetura técnica

## Fluxo de dados

1. O simulador representa dispositivos instalados em pontos do Campus Central.
2. As leituras são enviadas à API NGSI-LD do Orion-LD.
3. O Orion-LD mantém entidades e subscriptions no MongoDB.
4. Uma subscription encaminha notificações de `AirQualityObserved` ao QuantumLeap.
5. O QuantumLeap persiste as séries temporais no CrateDB.
6. O Grafana consulta o banco para compor painéis.
7. A GE de análise consulta a camada histórica e retorna uma interpretação.

## Por que NGSI-LD?

NGSI-LD permite representar entidades e propriedades com identificadores e contexto semântico. Isso facilita combinar dados de diferentes sensores e fontes, mantendo uma estrutura comum.

## Persistência em duas camadas

- MongoDB: estado atual/contexto gerenciado pelo Orion-LD.
- CrateDB: histórico de medições encaminhado pelo QuantumLeap.

A duplicidade é intencional: uma camada atende ao contexto atual e a outra permite consultas temporais.

## Segurança

A arquitetura-alvo considera Keyrock como Identity Management e Wilma como PEP Proxy. A versão inicial não ativa o fluxo OAuth2 completo; os componentes devem ser configurados com aplicação, credenciais, segredo de token, endpoint protegido e caminhos públicos mínimos antes de qualquer demonstração externa.

## GE com LLM

O serviço `ge-analysis` representa o ponto de integração de uma Generic Enabler de análise. A implementação incluída verifica a disponibilidade de dados e devolve um resultado determinístico. Para integrar um LLM, deve-se adicionar um provedor, guardar a chave em variável de ambiente/secret e enviar somente agregações necessárias, sem dados pessoais. A resposta do modelo deve ser tratada como explicação auxiliar, não como medição ou diagnóstico.

## Limitações conhecidas

A subscription e a compatibilidade entre versões de Orion-LD/QuantumLeap precisam ser verificadas no ambiente Docker executado. O esquema das tabelas do CrateDB depende das notificações recebidas; por isso as consultas SQL finais do dashboard devem ser ajustadas após a primeira ingestão.

## Integração temporal e compatibilidade

A documentação do QuantumLeap descreve o recebimento por uma subscription NGSIv2 do Orion, com notificações para `/v2/notify`. O Orion-LD disponibiliza uma API de compatibilidade NGSIv2; por isso o bootstrap cadastra a subscription nesse endpoint, enquanto a aplicação mantém o modelo de entidades na API NGSI-LD. O suporte NGSI-LD do QuantumLeap é descrito como experimental e possui limitações, inclusive para atributos temporais. Essa integração deve ser validada observando os logs e as tabelas criadas no CrateDB.
