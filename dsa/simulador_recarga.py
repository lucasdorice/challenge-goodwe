# ══════════════════════════════════════════════════════════════════════════════
#  CHARGEGRID HUB — Simulador de Sessão de Recarga (DSA - Sprint 1)
# ══════════════════════════════════════════════════════════════════════════════
#
#  Este programa simula uma sessão completa de recarga de veículo elétrico,
#  reproduzindo o que o tótem ChargeGrid Hub faria na prática.
#
#  Estrutura:
#    Etapa 1 → Entrada de dados (input + validação)
#    Etapa 2 → Lógica da sessão (loop de recarga com função P(t) de MMC)
#    Etapa 3 → Cálculo de tarifação (faixas horárias + desconto RFID)
#    Etapa 4 → Saída formatada (recibo estilo tótem)
#
#  Função de potência usada (da matéria MMC):
#    P(t) = 18 + 24t / (t + 2)
#    - t em minutos, P em kW
#    - Potência inicial: 18 kW (quando t=0)
#    - Potência máxima teórica: 42 kW (quando t→∞)
#
# ══════════════════════════════════════════════════════════════════════════════


# ─────────────────────────────────────────────────────────────────────────────
# DEFINIÇÕES E CONSTANTES
# ─────────────────────────────────────────────────────────────────────────────

# Capacidades de bateria por tipo de veículo (em kWh)
# Esses valores representam a capacidade total da bateria de cada categoria.
CAPACIDADE_BATERIA = {
    "compacto": 40,  # Ex: Renault Zoe, Fiat 500e
    "suv": 75,  # Ex: BYD Yuan Plus, Tesla Model Y
    "utilitario": 100,  # Ex: Rivian R1T, Mercedes eVito
}

# Tarifas por faixa horária (R$/kWh)
# Reflete o custo da energia de acordo com o horário de uso da rede elétrica.
TARIFAS = {
    "pico": 1.50,  # 18h às 21h — horário de maior demanda na rede
    "intermediario": 1.00,  # 7h às 17h e 21h às 23h
    "fora_de_pico": 0.60,  # 23h às 6h — energia mais barata, menos demanda
}

# Desconto para pagamento via RFID (usuário recorrente cadastrado)
DESCONTO_RFID = 0.10  # 10% de desconto


# ─────────────────────────────────────────────────────────────────────────────
# FUNÇÕES AUXILIARES
# ─────────────────────────────────────────────────────────────────────────────


def potencia_instantanea(t):
    """
    Calcula a potência de carregamento no instante t (em minutos).

    Função P(t) = 18 + 24t / (t + 2)

    - Quando t = 0: P = 18 kW (potência inicial)
    - Quando t → ∞: P → 42 kW (potência máxima — assíntota horizontal)
    - A potência cresce rapidamente no início e desacelera com o tempo.

    Parâmetros:
        t (int/float): tempo em minutos desde o início da sessão

    Retorna:
        float: potência em kW naquele instante
    """
    return 18 + (24 * t) / (t + 2)


def classificar_horario(hora):
    """
    Classifica o horário em uma das três faixas tarifárias.

    Faixas:
        - Pico:          18h às 21h (inclui 18, 19, 20, 21)
        - Intermediário:  7h às 18h e 21h às 23h
        - Fora de pico:  23h às 6h

    Parâmetros:
        hora (float): hora do dia (0 a 23.99), aceita frações (ex: 13.5 = 13h30)

    Retorna:
        str: nome da faixa ("pico", "intermediario" ou "fora_de_pico")
    """
    if 18 < hora <= 21:
        return "pico"
    elif (7 <= hora <= 18) or (22 <= hora <= 23):
        return "intermediario"
    else:
        return "fora_de_pico"


def nome_faixa(faixa):
    """
    Retorna o nome legível da faixa horária para exibição no recibo.

    Parâmetros:
        faixa (str): identificador da faixa

    Retorna:
        str: nome formatado para exibição
    """
    nomes = {
        "pico": "pico",
        "intermediario": "intermediário",
        "fora_de_pico": "fora de pico",
    }
    return nomes.get(faixa, faixa)


import re


def parse_horario(texto):
    """
    Converte diferentes formatos de horário em um float (horas decimais).

    Formatos aceitos:
        - "13:45"  → 13.75
        - "13h30"  → 13.5
        - "13h"    → 13.0
        - "10.5"   → 10.5  (10h30)
        - "13"     → 13.0
        - "13:00"  → 13.0

    Parâmetros:
        texto (str): horário digitado pelo usuário

    Retorna:
        float: horário em horas decimais (ex: 13.75 para 13:45)

    Raises:
        ValueError: se o formato não for reconhecido ou valores inválidos
    """
    texto = texto.strip().lower()

    # Formato "13h30" ou "13h"
    match = re.match(r"^(\d{1,2})h(\d{1,2})?$", texto)
    if match:
        horas = int(match.group(1))
        minutos = int(match.group(2)) if match.group(2) else 0
        if horas > 23 or minutos > 59:
            raise ValueError("Horário fora do intervalo válido.")
        return horas + minutos / 60

    # Formato "13:45" ou "13:00"
    match = re.match(r"^(\d{1,2}):(\d{2})$", texto)
    if match:
        horas = int(match.group(1))
        minutos = int(match.group(2))
        if horas > 23 or minutos > 59:
            raise ValueError("Horário fora do intervalo válido.")
        return horas + minutos / 60

    # Formato decimal "10.5" ou inteiro "13"
    valor = float(texto)
    if valor < 0 or valor >= 24:
        raise ValueError("Horário fora do intervalo válido.")
    return valor


def formatar_horario(hora_decimal):
    """
    Converte hora decimal para formato HH:MM para exibição.

    Parâmetros:
        hora_decimal (float): hora em formato decimal (ex: 13.75)

    Retorna:
        str: horário formatado (ex: "13:45")
    """
    horas = int(hora_decimal)
    minutos = int(round((hora_decimal - horas) * 60))
    return f"{horas:02d}:{minutos:02d}"


# ─────────────────────────────────────────────────────────────────────────────
# ETAPA 1 — ENTRADA DE DADOS (com validação completa)
# ─────────────────────────────────────────────────────────────────────────────
# Aqui coletamos todas as informações necessárias para a sessão de recarga.
# Cada entrada é validada para garantir dados consistentes, assim como
# um sistema real faria (o tótem não pode aceitar dados inválidos).


def coletar_dados():
    """
    Coleta e valida todos os dados de entrada do usuário.

    Entradas solicitadas:
        1. Nome ou ID do usuário
        2. Tipo de veículo (compacto / suv / utilitário)
        3. Nível atual da bateria (0% a 100%)
        4. Nível desejado (maior que o atual, até 100%)
        5. Horário da recarga (0h a 23h)
        6. Método de pagamento (pix / cartão / rfid)

    Retorna:
        dict: dicionário com todos os dados validados
    """

    print("\n══════════════════════════════════════════")
    print("     CHARGEGRID HUB — NOVA SESSÃO")
    print("══════════════════════════════════════════\n")

    # 1. Nome / ID do usuário
    # Validação: não pode ser vazio
    while True:
        nome_usuario = input("📛 Nome ou ID do usuário: ").strip()
        if nome_usuario:
            break
        print("   ⚠ O nome não pode ser vazio. Tente novamente.")

    # 2. Tipo de veículo
    # Validação: aceita número (1/2/3) ou nome (compacto/suv/utilitario)
    # O tipo de veículo determina a capacidade da bateria (em kWh)
    opcoes_veiculo = {"1": "compacto", "2": "suv", "3": "utilitario"}
    nomes_validos = list(CAPACIDADE_BATERIA.keys())
    while True:
        print("\n🚗 Tipos de veículo disponíveis:")
        print("   1 - Compacto (40 kWh)")
        print("   2 - SUV (75 kWh)")
        print("   3 - Utilitário (100 kWh)")
        escolha = input("   Escolha (1/2/3 ou nome): ").strip().lower()
        if escolha in opcoes_veiculo:
            tipo_veiculo = opcoes_veiculo[escolha]
            break
        elif escolha in nomes_validos:
            tipo_veiculo = escolha
            break
        print("   ⚠ Opção inválida. Digite 1, 2, 3 ou o nome do veículo.")

    # 3. Nível atual da bateria (%)
    # Validação: deve ser um número entre 0 e 100
    while True:
        try:
            nivel_atual = float(input("\n🔋 Nível atual da bateria (%): "))
            if 0 <= nivel_atual <= 100:
                break
            print("   ⚠ O nível deve estar entre 0% e 100%.")
        except ValueError:
            print("   ⚠ Digite um número válido.")

    # 4. Nível desejado (%)
    # Validação: deve ser maior que o nível atual e no máximo 100
    while True:
        try:
            nivel_desejado = float(input("🎯 Nível desejado da bateria (%): "))
            if nivel_desejado > nivel_atual and nivel_desejado <= 100:
                break
            elif nivel_desejado <= nivel_atual:
                print(
                    f"   ⚠ O nível desejado deve ser maior que o atual ({nivel_atual}%)."
                )
            else:
                print("   ⚠ O nível máximo é 100%.")
        except ValueError:
            print("   ⚠ Digite um número válido.")

    # 5. Horário da recarga
    # Validação: aceita diversos formatos (13:45, 13h30, 13h, 10.5, 13)
    # O horário determina a faixa tarifária (pico, intermediário, fora de pico)
    while True:
        try:
            entrada_horario = input(
                "\n🕐 Horário da recarga (ex: 14:30, 14h30, 14h, 14.5, 14): "
            )
            horario = parse_horario(entrada_horario)
            break
        except ValueError:
            print("   ⚠ Formato inválido. Use: 14:30, 14h30, 14h, 14.5 ou 14")

    # 6. Método de pagamento
    # Validação: deve ser pix, cartão ou rfid
    # RFID recebe desconto de 10% (usuário recorrente)
    metodos_validos = ["pix", "cartao", "rfid"]
    while True:
        print("\n💳 Métodos de pagamento: pix, cartao, rfid")
        metodo_pagamento = input("   Método escolhido: ").strip().lower()
        if metodo_pagamento in metodos_validos:
            break
        print(f"   ⚠ Método inválido. Escolha entre: {', '.join(metodos_validos)}")

    # Retorna todos os dados validados em um dicionário organizado
    return {
        "nome": nome_usuario,
        "tipo_veiculo": tipo_veiculo,
        "nivel_atual": nivel_atual,
        "nivel_desejado": nivel_desejado,
        "horario": horario,
        "metodo_pagamento": metodo_pagamento,
        "capacidade_bateria": CAPACIDADE_BATERIA[tipo_veiculo],
    }


# ─────────────────────────────────────────────────────────────────────────────
# ETAPA 2 — LÓGICA DA SESSÃO (loop de recarga com função P(t))
# ─────────────────────────────────────────────────────────────────────────────
# Simula a recarga minuto a minuto usando a função de potência P(t) = 18 + 24t/(t+2).
# A cada minuto (iteração do loop):
#   1. Calcula a potência P(t) naquele instante
#   2. Converte para energia: kWh = P(t) × (1/60)   (pois 1 min = 1/60 de hora)
#   3. Acumula a energia total fornecida
#   4. Atualiza o nível da bateria
#   5. Verifica se atingiu o nível desejado → para o loop


def simular_recarga(dados):
    """
    Executa a simulação da recarga minuto a minuto.

    Usa um loop while que avança 1 minuto por iteração.
    Em cada iteração:
        - Calcula P(t) com a função da MMC
        - Acumula energia em kWh
        - Atualiza a porcentagem da bateria
        - Verifica condição de parada

    Parâmetros:
        dados (dict): dados da sessão coletados na Etapa 1

    Retorna:
        dict: resultados da simulação (energia total, duração, nível final)
    """

    capacidade = dados["capacidade_bateria"]  # kWh totais da bateria
    nivel_atual = dados["nivel_atual"]  # % inicial
    nivel_desejado = dados["nivel_desejado"]  # % alvo

    # Calcula quanta energia (kWh) precisa ser fornecida
    # Exemplo: bateria de 75 kWh, de 20% a 80% = 75 × (0.80 - 0.20) = 45 kWh
    energia_necessaria = capacidade * (nivel_desejado - nivel_atual) / 100

    energia_acumulada = 0.0  # kWh já fornecidos
    tempo = 0  # minutos decorridos

    print("\n⚡ Iniciando recarga...\n")

    # Loop principal: simula minuto a minuto
    # Condição de parada: energia acumulada atingiu o necessário
    while energia_acumulada < energia_necessaria:
        # 1. Calcula a potência neste instante usando P(t) da MMC
        potencia = potencia_instantanea(tempo)

        # 2. Calcula a energia fornecida neste minuto
        #    kWh = potência (kW) × tempo (horas)
        #    Como 1 minuto = 1/60 hora: energia_minuto = P(t) / 60
        energia_minuto = potencia / 60

        # 3. Verifica se não vai ultrapassar a energia necessária
        #    (para não "sobrecarregar" a bateria)
        if energia_acumulada + energia_minuto > energia_necessaria:
            energia_minuto = energia_necessaria - energia_acumulada

        # 4. Acumula a energia
        energia_acumulada += energia_minuto

        # 5. Avança o tempo
        tempo += 1

        # Exibe progresso a cada 5 minutos (para não poluir o terminal)
        if tempo % 5 == 0 or energia_acumulada >= energia_necessaria:
            percentual_atual = nivel_atual + (energia_acumulada / capacidade) * 100
            barra = (
                int(percentual_atual / 5) * "█" + (20 - int(percentual_atual / 5)) * "░"
            )
            print(
                f"   t={tempo:>3}min | P={potencia:>5.1f} kW | "
                f"E={energia_acumulada:>6.2f} kWh | "
                f"[{barra}] {percentual_atual:>5.1f}%"
            )

    # Calcula o nível final atingido
    nivel_final = nivel_atual + (energia_acumulada / capacidade) * 100

    print(f"\n✅ Recarga concluída em {tempo} minutos!\n")

    return {
        "energia_total": energia_acumulada,
        "duracao_minutos": tempo,
        "nivel_final": nivel_final,
    }


# ─────────────────────────────────────────────────────────────────────────────
# ETAPA 3 — CÁLCULO DE TARIFAÇÃO (faixas horárias + desconto RFID)
# ─────────────────────────────────────────────────────────────────────────────
# A tarifa depende do horário da recarga (definido na Etapa 1).
# Faixas:
#   - Pico (18h-21h):       R$ 1,50/kWh → energia mais cara
#   - Intermediário:        R$ 1,00/kWh → preço padrão
#   - Fora de pico:         R$ 0,60/kWh → incentiva recarga noturna
#
# Bônus: pagamento via RFID recebe 10% de desconto (fidelidade)


def calcular_tarifa(dados, resultado_recarga):
    """
    Calcula o custo total da sessão de recarga.

    Aplica a tarifa correspondente à faixa horária e, se o pagamento
    for via RFID, concede desconto de 10% (bônus de fidelidade).

    Parâmetros:
        dados (dict): dados da sessão (horário, método de pagamento)
        resultado_recarga (dict): resultados da simulação (energia total)

    Retorna:
        dict: detalhes da tarifação (faixa, tarifa, custo bruto, desconto, total)
    """

    # 1. Identifica a faixa horária com base no horário informado
    faixa = classificar_horario(dados["horario"])

    # 2. Obtém a tarifa por kWh da faixa identificada
    tarifa_kwh = TARIFAS[faixa]

    # 3. Calcula o custo bruto: energia total × tarifa
    energia = resultado_recarga["energia_total"]
    custo_bruto = energia * tarifa_kwh

    # 4. Aplica desconto de 10% se pagamento for RFID
    #    (incentivo para usuários recorrentes cadastrados)
    desconto = 0.0
    if dados["metodo_pagamento"] == "rfid":
        desconto = custo_bruto * DESCONTO_RFID

    # 5. Custo final = custo bruto - desconto
    custo_final = custo_bruto - desconto

    return {
        "faixa": faixa,
        "tarifa_kwh": tarifa_kwh,
        "custo_bruto": custo_bruto,
        "desconto": desconto,
        "custo_final": custo_final,
    }


# ─────────────────────────────────────────────────────────────────────────────
# ETAPA 4 — SAÍDA FORMATADA (recibo estilo tótem)
# ─────────────────────────────────────────────────────────────────────────────
# Imprime um recibo formatado no terminal, simulando a saída que o tótem
# ChargeGrid Hub mostraria na tela após uma sessão de recarga.


def imprimir_recibo(dados, resultado_recarga, tarifacao):
    """
    Imprime o recibo formatado da sessão de recarga no terminal.

    O recibo inclui:
        - Dados do usuário e veículo
        - Horário e faixa tarifária
        - Energia consumida e duração
        - Tarifa aplicada e custo total
        - Desconto RFID (se aplicável)
        - Método de pagamento

    Parâmetros:
        dados (dict): dados da sessão
        resultado_recarga (dict): resultados da simulação
        tarifacao (dict): detalhes da tarifação
    """

    # Formata o horário para exibição (ex: "14:30")
    horario_formatado = formatar_horario(dados["horario"])

    # Formata o tipo de veículo com primeira letra maiúscula
    tipo_veiculo = dados["tipo_veiculo"].capitalize()

    # Formata o método de pagamento para exibição
    metodos_display = {"pix": "Pix", "cartao": "Cartão", "rfid": "RFID"}
    metodo = metodos_display.get(dados["metodo_pagamento"], dados["metodo_pagamento"])

    # Imprime o recibo completo
    print("══════════════════════════════════════════")
    print("        CHARGEGRID HUB — RECIBO")
    print("══════════════════════════════════════════")
    print(f"  Usuário:        {dados['nome']}")
    print(f"  Veículo:        {tipo_veiculo} ({dados['capacidade_bateria']} kWh)")
    print(f"  Horário:        {horario_formatado} ({nome_faixa(tarifacao['faixa'])})")
    print(
        f"  Bateria:        {dados['nivel_atual']:.0f}% → {resultado_recarga['nivel_final']:.0f}%"
    )
    print(f"  Energia:        {resultado_recarga['energia_total']:.2f} kWh")
    print(f"  Duração:        {resultado_recarga['duracao_minutos']} minutos")
    print(f"  Tarifa:         R$ {tarifacao['tarifa_kwh']:.2f}/kWh")
    print("──────────────────────────────────────────")

    # Se houve desconto RFID, mostra o custo bruto e o desconto
    if tarifacao["desconto"] > 0:
        print(f"  Subtotal:       R$ {tarifacao['custo_bruto']:.2f}")
        print(f"  Desconto RFID:  -R$ {tarifacao['desconto']:.2f} (10%)")
        print("──────────────────────────────────────────")

    print(f"  TOTAL:          R$ {tarifacao['custo_final']:.2f}")
    print(f"  Pagamento:      {metodo} ✓")
    print("══════════════════════════════════════════")
    print()


# ─────────────────────────────────────────────────────────────────────────────
# PROGRAMA PRINCIPAL — Orquestra todas as etapas
# ─────────────────────────────────────────────────────────────────────────────
# O fluxo segue a mesma lógica que o tótem real executaria:
#   1. Autenticar e coletar dados → Etapa 1
#   2. Iniciar e simular a recarga → Etapa 2
#   3. Calcular o custo → Etapa 3
#   4. Emitir o recibo → Etapa 4


def main():
    """
    Função principal que executa o fluxo completo da sessão de recarga.

    Fluxo:
        coletar_dados() → simular_recarga() → calcular_tarifa() → imprimir_recibo()

    O programa pode ser executado múltiplas vezes (loop com opção de nova sessão).
    """

    print("\n" + "=" * 50)
    print("  ⚡ CHARGEGRID HUB — Simulador de Recarga ⚡")
    print("=" * 50)
    print("  Sistema de recarga inteligente para eletropostos")
    print("  Solução ChargeGrid Hub — Challenge GoodWe")
    print("=" * 50)

    while True:
        # ETAPA 1: Coleta e validação dos dados
        dados = coletar_dados()

        # ETAPA 2: Simulação da recarga (loop com P(t))
        resultado = simular_recarga(dados)

        # ETAPA 3: Cálculo da tarifa
        tarifacao = calcular_tarifa(dados, resultado)

        # ETAPA 4: Exibição do recibo
        imprimir_recibo(dados, resultado, tarifacao)

        # Pergunta se deseja iniciar nova sessão
        nova = input("🔄 Deseja iniciar nova sessão? (s/n): ").strip().lower()
        if nova != "s":
            print("\n👋 Obrigado por usar o ChargeGrid Hub!")
            print("   Até a próxima recarga! ⚡\n")
            break


# Ponto de entrada: só executa se o arquivo for rodado diretamente
# (não executa se for importado como módulo)
if __name__ == "__main__":
    main()
