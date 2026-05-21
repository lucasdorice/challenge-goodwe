# EV Challenge 2026 - Computer Organization and Architecture

## Integrantes
* Arthur Primo Brandão - RM:573572
* Felipe Gouveia Braga - RM:568956
* Isaías Hörlle Sobral - RM: 568990
* Leandro Cavaccini Brito - RM: 570556
* Lucas Dorice Dos Santos - RM: 568692
* Vinicius de Oliveira Coppola - RM: 571699



## 1. Descrição do Problema
Os sistemas modernos de eletropostos frequentemente utilizam softwares baseados em bibliotecas de alto nível rodando em hardwares genéricos. Essa abordagem introduz um alto overhead de processamento (excesso de instruções, branches e acessos constantes à memória externa). 

Identificamos que o processo de **autenticação de usuário** nesses pontos de recarga mantém a CPU e os periféricos ativos por muito mais tempo do que o necessário. Esse comportamento eleva o consumo energético total da estação de recarga e sabota a eficiência do ecossistema de mobilidade elétrica, indo na contramão do uso consciente de energias renováveis.

## 2. Proposta de Solução
A nossa solução consiste no desenvolvimento de um módulo de controle de baixo nível escrito puramente em **Linguagem Assembly**, projetado especificamente para sistemas embarcados e microcontroladores. O foco principal é otimizar de forma extrema as três rotinas mais críticas do eletroposto:
1. Autenticação de Usuários
2. Controle de Carga da Bateria
3. Leitura de Sensores

Ao programar em baixo nível, reduzimos drasticamente a quantidade de ciclos de clock necessários, permitindo que a Unidade de Microcontrolador (MCU) complete as tarefas de forma quase instantânea e retorne imediatamente para o **Modo de Baixo Consumo (Sleep Mode)**, mitigando o desperdício energético.

## 3. Arquitetura Utilizada e Justificativa
Optamos por trabalhar com a arquitetura **RISC (especificamente RISC-V)** pelos seguintes fatores técnicos:
* **Pipeline Previsível:** Instruções uniformes evitam stalls (pausas por conflitos), mantendo o fluxo de processamento contínuo.
* **Decodificação Simples:** Menos lógica de circuito integrada reduz o consumo de energia fixo por ciclo do chip.
* **Operações Diretas em Registradores:** O Assembly RISC nos permite manipular dados prioritariamente dentro dos registradores internos, cortando latências e acessos desnecessários à memória externa.

## 4. Resultados obtidos nos Testes (Simulação)
Validamos a eficácia lógica e a contagem de ciclos das rotinas utilizando o *Interactive RISC-V Simulator*. Os resultados obtidos foram os seguintes:

| Rotina Crítica | N° de Instruções | N° de Ciclos | Desempenho Alcançado |
| :--- | :---: | :---: | :--- |
| **Autenticador de Usuário** | 83 | 83 | ~1 Instrução por Ciclo (IPC = 1) |
| **Controle de Carga** | 85 | 85 | ~1 Instrução por Ciclo (IPC = 1) |
| **Leitura de Sensores** | 82 | 82 | ~1 Instrução por Ciclo (IPC = 1) |

*Nota sobre o desempenho:* O tempo de 41 segundos verificado nos testes reflete apenas a frequência reduzida de operação do simulador acadêmico (de aproximadamente 2 Hz). Em um cenário real com um microcontrolador físico operando entre 1 MHz e 100 MHz, essas exatas mesmas rotinas de 80 a 85 ciclos seriam concluídas na escala de **microsegundos**, tornando a operação imperceptível e altamente econômica.

## 5. Impacto Sustentável e Eficiência Energética
Ao sairmos do alto nível para rotinas enxutas em Assembly, eliminamos o consumo de hardware superdimensionado. A redução do tempo ativo da CPU faz com que os eletropostos passem a maior parte do tempo operacional em modo dormente (*sleep*). Em larga escala, essa economia de energia computacional reduz a pegada de carbono da infraestrutura de recarga e garante que a energia gerada por matrizes limpas (solar e eólica) seja direcionada para o que realmente importa: abastecer as baterias dos veículos elétricos.


link do GitHub do código escrito: https://github.com/ViniciusCoppola/COA-Marcos-Grilo