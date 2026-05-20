# ⚡ ChargeGrid Hub — Smart Demand Hub

> **FIAP EV Challenge 2026 — Solução Completa para o Challenge GoodWe (Sprint 1)**

O **ChargeGrid Hub** é uma plataforma inteligente projetada para a gestão de eletropostos **comerciais** da GoodWe. Ele integra controle de demanda, tarifação dinâmica, inteligência artificial preditiva e um chatbot operacional. A solução tem como objetivo transformar o carregador residencial HCA G2 da GoodWe em um ecossistema comercial completo, adicionando camadas de pagamento, comunicação e inteligência, sem a necessidade de alterar o hardware existente.

---

## 🎯 O Problema

O carregador HCA G2 da GoodWe é um excelente produto residencial, no entanto, para aplicações comerciais, ele enfrenta algumas limitações:
- ❌ **Sem mecanismo de cobrança:** Não há gateways de pagamento integrados.
- ❌ **Sem OCPP:** Dificulta a integração com plataformas de gestão e billing.
- ❌ **Gestão isolada:** Falta de monitoramento integrado para gerenciamento inteligente de demanda e precificação dinâmica.

## 💡 A Solução: ChargeGrid Hub

A solução propõe um ecossistema completo dividido em 3 camadas principais:

1. **Camada 1: O Tótem Físico (ChargeGrid Terminal)**
   - Funciona como um gateway de pagamento físico e *middleware*.
   - Conecta-se ao HCA G2 via **Modbus RS-485**.
   - Habilita autenticação e pagamentos via **RFID, NFC (Cartão) e Pix (QR Code dinâmico)**.
   - Lê dados de energia em tempo real (kWh consumido, potência).

2. **Camada 2: Plataforma Cloud (ChargeGrid Dashboard)**
   - Um sistema de inteligência em nuvem para o operador do eletroposto.
   - Fornece status em tempo real, faturamento, controle de tarifas, gestão de usuários e alertas.
   - Inclui aplicativo para os motoristas localizarem os eletropostos, reservarem horários e acompanharem sessões.

3. **Camada 3: IA Aplicada (ChargeGrid Brain)**
   - **Tarifação Dinâmica:** Ajuste de preços baseados em demanda, horário de pico e disponibilidade de energia solar.
   - **Previsão de Demanda:** IA preditiva para antecipar picos de consumo e otimizar o uso da infraestrutura.
   - **Chatbot Operacional:** Assistente com NLP para tirar dúvidas de motoristas e fornecer relatórios instantâneos aos operadores.

---

## 📁 Estrutura do Repositório (Entregas Sprint 1)

Este repositório está organizado conforme as disciplinas exigidas no Challenge Sprint 1. Cada diretório contém as soluções correspondentes desenvolvidas pelos integrantes da equipe.

```text
challenge1-goodwe/
├── README.md                          # Este arquivo
├── docs/                              # Documentação adicional do projeto
│
├── pcp/                               # Pensamento Computacional
│   ├── documentacao.pdf               # Pesquisa, pilares e solução proposta
│   ├── apresentacao.pdf               # Apresentação do projeto (Slides)
│   └── video.txt                      # Link do pitch (YouTube)
│
├── dsa/                               # Estruturas de Dados e Algoritmos
│   ├── simulador_sessao.py            # Simulador de recarga em Python
│   └── docs/                          # Lógica do programa
│
├── cs/                                # Computer Science (Circuitos Lógicos)
│   ├── circuito_logico.circ           # Circuito no Logisim (Liberação de carga)
│   ├── expressao_booleana.md          # Expressão booleana e tabelas
│   └── tabela_verdade.md
│
├── coa/                               # Organização e Arquitetura de Computadores
│   ├── controlador.asm                # Código Assembly (Controle do tótem em baixo nível)
│   └── README.md
│
├── pai/                               # Projeto de IA (Chatbot)
│   ├── fluxograma.png                 # Fluxo do ChargeGrid Assistant
│   ├── system_prompt.md               # Prompt base do assistente
│   └── modelo_teste.md                # Base de perguntas e respostas de teste
│
├── mlpam/                             # Modelagem Linear (Estatística e Dados)
│   ├── base_dados.csv                 # Dataset de eletropostos (Open Charge Map/Kaggle)
│   ├── analise_frequencia.py          # Script de distribuição e insights
│   └── relatorio_tecnico.pdf
│
├── mmc/                               # Modelagem Matemática
│   └── resolucao_manuscrita.pdf       # Cálculos matemáticos P(t) à mão
│
└── sers/                              # Sustentabilidade e Energia Renovável
    └── README.md                      # Impactos positivos e eficiência energética
```

---

## 💰 Modelos de Negócio e Sustentabilidade

A implementação do **ChargeGrid Hub** desbloqueia novas linhas de receita para a GoodWe e operadores, tais como a venda do tótem, planos SaaS de assinatura da plataforma, taxas de transação e publicidade nos displays ociosos. 

Além disso, promove a **Sustentabilidade**, incentivando o carregamento em horários fora de pico para evitar uso de matrizes termelétricas e cruzando serviços (*cross-sell*) por meio de descontos em recargas atrelados a estabelecimentos que usam **Inversores Solares GoodWe**.

---

**Equipe:**

Arthur Primo Brandão - RM: 573572
Felipe Gouveia Braga - RM: 568956
Isaías Hörlle Sobral - RM: 568990
Leandro Cavaccini Brito - RM: 570556
Lucas Dorice Dos Santos - RM: 568692
Vinicius de Oliveira Coppola - RM: 571699

**Data de Entrega Sprint 1:** 22/05/2026
