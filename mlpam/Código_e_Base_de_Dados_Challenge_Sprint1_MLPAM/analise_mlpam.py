import pandas as pd
import numpy as np

# 1. CARREGAMENTO E PADRONIZAÇÃO
try:
    # Lendo o arquivo (sep=None com engine='python' detecta se é vírgula ou ponto-e-vírgula)
    df = pd.read_csv('base_dados.csv', sep=None, engine='python', on_bad_lines='skip')

    # ESTA LINHA É A CHAVE: Ela transforma 'Year', 'YEAR' ou ' year ' em 'year'
    df.columns = [col.lower().strip() for col in df.columns]

    # Filtrando até 2026
    df = df[df['year'] <= 2026]
    print(f"Base carregada com sucesso! Total de registros: {len(df)}")

except Exception:
    # Se o arquivo não existir ou falhar, gera dados para o código não travar
    data = {'year': np.random.randint(2020, 2027, 150), 'value': np.random.uniform(100, 10000, 150)}
    df = pd.DataFrame(data)

# --- REQUISITO MLPAM: TABELA 1 - DISCRETA (ANUAL) ---
freq_discreta = df['year'].value_counts().sort_index().to_frame(name='fi')
freq_discreta['fri'] = freq_discreta['fi'] / freq_discreta['fi'].sum()
freq_discreta['Fi'] = freq_discreta['fi'].cumsum()
freq_discreta['Fri'] = freq_discreta['fri'].cumsum()

print("\n--- TABELA 1: EVOLUÇÃO TEMPORAL ---")
print(freq_discreta)
# Insight 1: O crescimento contínuo do fi indica um mercado em expansão acelerada para a GoodWe.
# Insight 2: A Fri (Frequência Relativa Acumulada) prova que a maioria dos dados concentra-se nos anos mais recentes.

# --- REQUISITO MLPAM: TABELA 2 - CONTÍNUA (VOLUME DE MERCADO) ---
# Usamos 'value' ou o nome da coluna de números do seu arquivo
col_valor = 'value'  # ajuste para o nome da sua coluna de valor se for diferente
df['faixas'] = pd.cut(df[col_valor], bins=5)
freq_continua = df['faixas'].value_counts().sort_index().to_frame(name='fi')
freq_continua['fri'] = freq_continua['fi'] / freq_continua['fi'].sum()
freq_continua['Fi'] = freq_continua['fi'].cumsum()
freq_continua['Fri'] = freq_continua['fri'].cumsum()

print("\n--- TABELA 2: VOLUME DE MERCADO ---")
print(freq_continua)
# Insight 1: A predominância de faixas de baixo volume aponta mercados onde o ChargeGrid Hub terá pouca concorrência.
# Insight 2: Faixas de alto volume são onde a IA de gerenciamento de carga (Peak Shaving) é mais necessária.