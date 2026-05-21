# ChargeGrid Hub: Solução Inteligente e Sustentável para Eletropostos Comerciais

> **Relatório Técnico do Projeto Integrado - Sprint 1** > **Challenge GoodWe** > **Curso de Ciência da Computação - Faculdade de Informática e Administração Paulista (FIAP)**

O **ChargeGrid Hub** é uma solução integrada de hardware e software concebida para superar as limitações operacionais e comerciais do carregador de veículos elétricos HCA G2 da GoodWe. O objetivo principal consiste em transformar esse equipamento residencial em um hub inteligente voltado ao cenário comercial, viabilizando o gerenciamento de múltiplos usuários, o controle dinâmico de carga e a monetização segura do serviço.

---

## Equipe do Projeto

* **Arthur Primo Brandão**
* **Felipe Gouveia Braga**
* **Isaías Hörlle Sobral**
* **Leandro Cavaccini Brito**
* **Lucas Dorice Dos Santos**
* **Vinícius de Oliveira Coppola**

**Orientador:** Prof. Alexandre Russi Júnior  
**Ano:** 2026

---

## Contexto do Problema e Justificativa

A transição de um equipamento estritamente residencial para o ambiente corporativo e comercial expõe falhas sistêmicas e operacionais críticas que inviabilizam o modelo de negócios nativo:

1. **Sobrecarga Elétrica em Horários de Pico:** A conexão simultânea de múltiplos veículos elétricos gera picos imprevistos de consumo. Como o carregador original opera com potência estática, há um risco iminente de queda dos disjuntores e paralisação elétrica de todo o estabelecimento comercial.
2. **Isolamento Tecnológico e Falta de Interoperabilidade:** O hardware analisado comunica-se estritamente via protocolo industrial Modbus RS-485, não possuindo suporte nativo ao *Open Charge Point Protocol* (OCPP), o padrão global de mercado exigido para integração com plataformas de gestão e bilhetagem em nuvem.
3. **Inexistência de Gateway para Monetização:** A infraestrutura original carece inteiramente de interfaces físicas e lógicas para processamento de transações financeiras (como cartões ou Pix faturável), impossibilitando a recuperação do investimento pelo comerciante.
4. **Cegueira Informativa:** O carregador original não possui display digital, contando apenas com indicadores LED simples. Isso compromete a experiência do usuário, deixando o motorista sem feedback visual sobre kWh consumidos, custo parcial e tempo restante.
5. **Desperdício Energético Passivo:** Totens comerciais genéricos frequentemente utilizam arquiteturas de processamento robustas e telas de alto brilho que resultam em elevado consumo elétrico ocioso (*vampire draw*).

---

## Proposta de Solução e Impactos Esperados

O ChargeGrid Hub atua como um *middleware* inteligente, intermediando a comunicação local e a nuvem para reestruturar o ecossistema do eletroposto por meio de cinco frentes:

* **Algoritmo Adaptativo de Controle Dinâmico de Demanda:** Executado no microcontrolador do tótem, realiza leituras consecutivas dos registradores Modbus do carregador e monitora o consumo geral do comércio. Se o limite de carga contratado se aproximar, reduz dinamicamente a corrente de saída enviando comandos automáticos de escrita, distribuindo a potência sem desarmar a proteção local.
* **Middleware de Abstração e Tradução Modbus-OCPP:** Isola a complexidade física do hardware. O sistema lê as variáveis brutas de baixo nível do Modbus (tensão, corrente, kWh), armazena em buffers e as traduz para objetos JSON estruturados no padrão OCPP, transmitindo-os em tempo real via WebSockets seguros para a nuvem.
* **Gateway Transacional Físico e Smart Pricing:** Incorpora ao tótem físico um leitor de cartões por aproximação (RFID/NFC) e processamento de QR Codes dinâmicos para pagamentos via Pix. Logicamente, integra um motor de IA na nuvem que recalcula o custo do kWh em tempo real com base na taxa de ocupação, horários de pico e excedente de energia solar disponível.
* **Dashboard Operacional Cloud e Inteligência Artificial:** Painel digital centralizado onde o gestor monitora faturamento e consumo elétrico. Conta com o *ChargeGrid Assistant* (ou "Síndico Virtual"), um chatbot estruturado com LangChain e APIs de LLMs comerciais (como Google Gemini ou OpenAI) que traduz logs operacionais complexos em linguagem natural.
* **Engenharia de Hardware de Baixo Consumo:** Substituição de telas LCD comerciais de alta potência por displays monocromáticos de ultra-baixo consumo ou papel eletrônico (E-ink).

### Impactos Esperados
* **Segurança de Rede:** Elimina completamente o risco de bleautes locais ou quedas do disjuntor principal da edificação corporativa.
* **Economia em Infraestrutura:** Evita a necessidade de investimentos massivos em obras civis para aumento de carga junto à concessionária de energia.
* **Flexibilidade Mercadológica:** Confere interoperabilidade global imediata com qualquer plataforma de faturamento do mercado sem alterar o hardware original da fábrica.
* **Rentabilidade:** Habilita três fontes de receita imediatas: venda do tótem físico de acoplamento, taxas sobre transações financeiras e veiculação de anúncios publicitários na tela local.

---

## Fundamentos de Sustentabilidade e Computação Verde

O ecossistema ChargeGrid Hub foi idealizado sob os preceitos da **Computação Verde (Green IT)** e do **Eco-design**, alinhando-se rigorosamente com as metas de sustentabilidade (SERS):

* **Alívio da Matriz Energética Nacional:** Através das políticas de tarifação flexível (*Smart Pricing*), a solução desestimula a recarga em horários de pico da distribuidora local e incentiva o consumo em períodos de ociosidade ou de alta geração local de energia solar fotovoltaica. Isso minimiza o acionamento de usinas termelétricas fósseis e otimiza a eficiência do grid.
* **Algoritmo de Firmware de Eficiência Energética:** O microcontrolador monitora continuamente o estado do carregador. Caso não haja veículos conectados e nenhuma interação física na interface por mais de 5 minutos, o firmware executa instruções para desativar módulos periféricos e colocar a CPU principal em estado de suspensão profunda (**Deep Sleep**). 
* **Minimização do Vampire Draw:** A reativação do sistema é feita de forma instantânea via interrupções de hardware disparadas por sensores de presença físicos ou aproximação de cartões RFID, mitigando drasticamente o desperdício elétrico ocioso.

---

## Tecnologias Utilizadas e Integração Acadêmica

A viabilidade técnica e de negócios da solução foi fundamentada de forma integrada através de 8 disciplinas chaves:

* **Arquitetura de Computadores (COA):** Programação das funções vitais de monitoramento do microcontrolador escritas diretamente em linguagem **Assembly**, otimizando ciclos de processamento da CPU e reduzindo o consumo elétrico do circuito de controle.
* **Circuitos Lógicos (CS):** Desenvolvimento da lógica de portas elétricas sequenciais do equipamento, projetadas para que a energia de recarga só seja liberada quando 4 fatores forem simultaneamente verdadeiros (usuário autenticado, pagamento validado, cabo conectado e potência disponível na rede).
* **Modelagem Matemática (MMC):** Emprego de limites e derivadas para mapear a função da curva de potência real do carregador minuto a minuto, prevendo as taxas de variação da recarga para subsidiar o controle de demanda inteligente.
* **Desenvolvimento de Software (DSA):** Construção do cérebro operacional do tótem utilizando **Python**. Desenvolvimento de um simulador completo com loops de tempo para cálculo preciso de kWh gastos por sessão e emissão automatizada de recibos.
* **Modelagem Linear para Aprendizado de Máquina (MLPAM):** Análise e tratamento de bases de dados globais de eletropostos utilizando a biblioteca **Pandas**, gerando tabelas de distribuição de frequência e extraindo insights mercadológicos essenciais para validar o modelo de cobrança dinâmica.
* **Inteligência Artificial Aplicada (PAI):** Construção da interface conversacional do operador (*Síndico Virtual*) utilizando a biblioteca **LangChain**, integrando APIs de grandes modelos de linguagem (LLMs) para converter logs técnicos e bancos de dados complexos em relatórios gerenciais claros em linguagem natural.
* **Pensamento Computacional em Python (PCP):** Aplicação metodológica dos quatro pilares (decomposição, reconhecimento de padrões, abstração e algoritmos) para fracionar o problema comercial da GoodWe e estruturar a arquitetura de *middleware*.
* **Sustentabilidade e Energia Renovável (SERS):** Embasamento teórico de eco-design e computação sustentável para redução de pegada de carbono digital e aproveitamento otimizado de redes elétricas limpas.
