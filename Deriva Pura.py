import numpy as np
import matplotlib.pyplot as plt

# --------------------------
# PARÂMETROS DA SIMULAÇÃO (Cenário 1: Deriva Pura)
# --------------------------
N = 10             # Tamanho populacional (diploide → 2N alelos)
T = 200            # Número de gerações
R = 20             # Número de trajetórias (réplicas)
p0 = 0.5           # Frequência inicial do alelo A (para ver a deriva em ambas as direções)

# --------------------------
# FUNÇÃO DO MODELO WF NEUTRO
# --------------------------
def wf_neutral_next_gen(p, N):
    """
    Uma geração do modelo Wright–Fisher neutro (deriva pura).
    Retorna p_{t+1}.
    """
    # np.random.binomial(n, p) é o coração da Deriva Genética (amostragem)
    k = np.random.binomial(2*N, p)    # número de cópias do alelo A na próxima geração
    return k / (2*N)

# --------------------------
# SIMULAÇÃO
# --------------------------
trajectories = np.zeros((R, T))
# Inicializa com NaN. Se o valor for preenchido, significa que houve fixação/perda.
fixation_times = np.full(R, np.nan) 

for r in range(R):
    p = p0
    trajectories[r, 0] = p

    for t in range(1, T):
        p = wf_neutral_next_gen(p, N)
        trajectories[r, t] = p

        # Detecta fixação/perda (estados absorventes: p=0 ou p=1)
        if np.isnan(fixation_times[r]) and (p == 0 or p == 1):
            fixation_times[r] = t
        
        # O loop continua, mas o valor de p será 0 ou 1, mantendo o estado
        if p == 0 or p == 1:
            pass 

# --------------------------
# GRÁFICO 1: TRAJETÓRIAS MONTE CARLO
# --------------------------
plt.figure(figsize=(10,5))
for r in range(R):
    plt.plot(trajectories[r], alpha=0.8)
plt.title(f"Cenário 1: Wright–Fisher (Deriva Pura) – {R} Trajetórias (N={N})")
plt.xlabel("Gerações")
plt.ylabel("Frequência Alélica p")
plt.ylim(0, 1)
plt.grid(alpha=0.3)
plt.savefig("WF_DerivaPura_Trajetorias.png", bbox_inches='tight')
plt.show()

# --------------------------
# GRÁFICO 2: DISTRIBUIÇÃO DO TEMPO ATÉ FIXAÇÃO/PERDA
# --------------------------
# Filtra os tempos que não são NaN (ou seja, que fixaram ou perderam dentro de T=200)
valid_times = fixation_times[~np.isnan(fixation_times)]
num_fixed = len(valid_times)

plt.figure(figsize=(8, 4))
# Cria um histograma dos tempos. Bins de 10 em 10 gerações.
plt.hist(valid_times, bins=np.arange(0, T + 10, 10), edgecolor='black', alpha=0.7)

plt.title(f"Distribuição do Tempo até Fixação/Perda (N={N})")
plt.xlabel("Tempo (Gerações)")
plt.ylabel("Contagem de Trajetórias")
plt.text(T * 0.7, plt.ylim()[1] * 0.8, f"Total de Fixações/Perdas: {num_fixed}/{R}", 
         fontsize=10, bbox=dict(facecolor='white', alpha=0.5))
plt.grid(alpha=0.3)
plt.savefig("WF_DerivaPura_HistogramaTempo.png", bbox_inches='tight')
plt.show()

# --------------------------
# SAÍDAS NUMÉRICAS
# --------------------------
print("\n" + "="*40)
print("RESULTADOS (Cenário 1: Deriva Pura)")
print(f"N = {N}, Gerações = {T}, Réplicas = {R}, p0 = {p0}")
print("="*40)
print(f"Proporção de trajetórias que fixaram/perderam = {num_fixed / R:.2f}")

print("\nTempos até Fixação/Perda (Gerações):")
print(fixation_times)
print(f"\nTempo Médio de Fixação/Perda (trajetórias completadas): {np.mean(valid_times):.1f} gerações")