"""
Análise empírica da Lei de Moore usando dataset público.

Modelo ajustado:
    log10(T) = a*t + b

Saídas:
- Impressão dos dados ordenados
- Tempo médio de duplicação
- R² do modelo
- Gráfico salvo em alta resolução
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ==========================================
# 1. Carregamento do dataset
# ==========================================

url = "https://gist.githubusercontent.com/emartin59/0345adc1a60ad58433bb9b24113f490b/raw/Moore%27s_Law.csv"
df = pd.read_csv(url)


# ==========================================
# 2. Limpeza e preparação
# ==========================================

# Remover vírgulas dos números
df["Transistors"] = (
    df["Transistors"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

# Converter para numérico
df["Transistors"] = pd.to_numeric(df["Transistors"], errors="coerce")
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")

# Remover valores inválidos
df = df.dropna(subset=["Processor", "Year", "Transistors"])

# Ordenar cronologicamente
df = df.sort_values(by="Year")


# ==========================================
# 3. Impressão dos dados utilizados
# ==========================================

print("\nProcessador | Ano | Número de Transistores")
print("-" * 60)

for _, row in df.iterrows():
    print(f"{row['Processor']} | {int(row['Year'])} | {int(row['Transistors'])}")


# ==========================================
# 4. Ajuste exponencial
# ==========================================

anos = df["Year"].values
transistores = df["Transistors"].values

log_trans = np.log10(transistores)

coef = np.polyfit(anos, log_trans, 1)
a, b = coef

anos_fit = np.linspace(min(anos), max(anos), 400)
log_fit = np.polyval(coef, anos_fit)
trans_fit = 10 ** log_fit


# ==========================================
# 5. Métricas estatísticas
# ==========================================

tempo_duplicacao = np.log10(2) / a

log_pred = np.polyval(coef, anos)
ss_res = np.sum((log_trans - log_pred) ** 2)
ss_tot = np.sum((log_trans - np.mean(log_trans)) ** 2)
r2 = 1 - (ss_res / ss_tot)


# ==========================================
# 6. Resultados numéricos
# ==========================================

print("\n===== RESULTADOS DO MODELO =====")
print(f"Coeficiente angular (a): {a}")
print(f"Tempo médio de duplicação (anos): {tempo_duplicacao}")
print(f"Coeficiente de determinação R²: {r2}")


# ==========================================
# 7. Plot
# ==========================================

plt.figure(figsize=(8, 5))
plt.yscale("log")

plt.scatter(anos, transistores)
plt.plot(anos_fit, trans_fit)

plt.xlabel("Ano")
plt.ylabel("Número de Transistores (escala log)")
plt.title("Lei de Moore – Ajuste Exponencial")

plt.tight_layout()
plt.savefig("lei_de_moore.png", dpi=300)
plt.show()
