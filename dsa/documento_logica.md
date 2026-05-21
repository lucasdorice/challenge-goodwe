# Documento de Lógica — Simulador de Sessão de Recarga

## 1. Visão Geral

O programa `simulador_recarga.py` simula uma sessão completa de recarga de veículo elétrico no contexto do **ChargeGrid Hub**. O simulador reproduz o fluxo que o tótem real executaria: desde a identificação do usuário até a emissão do recibo.

## 2. Estrutura do Código

| Etapa | Função | Responsabilidade |
|-------|--------|------------------|
| 1 | `coletar_dados()` | Entrada e validação dos dados do usuário |
| 2 | `simular_recarga()` | Loop de simulação minuto a minuto |
| 3 | `calcular_tarifa()` | Cálculo do custo com base na faixa horária |
| 4 | `imprimir_recibo()` | Exibição formatada do recibo |

## 3. Por que usamos `while`

### a) Validação de entradas (Etapa 1)
Não sabemos quantas tentativas o usuário vai precisar. O `while True` repete até que um valor válido seja digitado (`break`).

### b) Simulação da recarga (Etapa 2)
A duração depende da potência variável P(t). Não é possível saber antecipadamente quantos minutos serão necessários, então `while` com condição de parada (energia acumulada ≥ necessária) é ideal.

## 4. Por que usamos `if/elif/else`

### a) Classificação do horário (Etapa 3)
Cada horário cai em exatamente uma faixa tarifária (pico / intermediário / fora de pico). O `if/elif/else` é a estrutura ideal para decisões mutuamente exclusivas.

### b) Desconto RFID
O desconto de 10% só se aplica se o pagamento for via RFID. Decisão binária com `if`.

## 5. A Função P(t) — Conexão com MMC

`P(t) = 18 + 24t / (t + 2)` modela a potência ao longo do tempo:

- **t = 0** → P = 18 kW (potência inicial)
- **t = 1** → P = 26 kW (cresce rápido)
- **t → ∞** → P → 42 kW (assíntota horizontal)

No código: `energia_minuto = P(t) / 60` (1 minuto = 1/60 hora).

## 6. Validações Implementadas

| Entrada | Validação |
|---------|-----------|
| Nome | Não pode ser vazio |
| Tipo de veículo | compacto, suv ou utilitário |
| Nível atual | Número entre 0 e 100 |
| Nível desejado | Maior que o atual, máximo 100 |
| Horário | Inteiro entre 0 e 23 |
| Pagamento | pix, cartao ou rfid |

## 7. Pensamento Computacional Aplicado

- **Decomposição:** Problema dividido em 4 etapas independentes
- **Padrão:** Potência segue curva que cresce rápido e desacelera
- **Abstração:** Sessão = autenticar → medir → calcular → cobrar
- **Algoritmo:** Loop com condição de parada definida
