import numpy as np
import matplotlib.pyplot as plt

# --------------------------
# PARÂMETROS DA SIMULAÇÃO (Cenário 2: Deriva + Seleção)
# --------------------------
N = 10            
T = 200            
R = 15             
p0 = 0.5           
s = 0.05            
h = 0.5            # NOVO: Coeficiente de Dominância (0.5 = Aditivo)

# --------------------------
# FUNÇÃO DO MODELO WF COM SELEÇÃO (VERSÃO PADRÃO DIPLOIDE)
# --------------------------
def wf_selection_next_gen_diploid(p, N, s, h):
    """
    Uma geração do modelo Wright–Fisher com Seleção (Modelo Aditivo/Diploide).
    Calcula a frequência esperada (p') usando fitness genotípico.
    Retorna p_{t+1}.
    """
    q = 1 - p
    
    # 1. DEFINIÇÃO DOS FITNESS GENOTÍPICOS (W)
    W_AA = 1 + s        # Fitness do homozigoto vantajoso
    W_Aa = 1 + h * s    # Fitness do heterozigoto
    W_aa = 1            # Fitness do homozigoto desvantajoso
    
    # 2. CÁLCULO DO FITNESS MÉDIO DA POPULAÇÃO (W_barra)
    # W_barra = p^2*W_AA + 2pq*W_Aa + q^2*W_aa
    W_barra = p*p * W_AA + 2*p*q * W_Aa + q*q * W_aa
    
    # 3. CÁLCULO DA FREQUÊNCIA ESPERADA APÓS SELEÇÃO (p')
    # p' = (p*W_A_barra) / W_barra
    # W_A_barra é o fitness médio do alelo A (frequência de A nos gametas da próxima geração)
    W_A_barra = p * W_AA + q * W_Aa 
    p_prime = W_A_barra * p / W_barra 
    
    # Garantir que p' esteja no intervalo [0, 1]
    p_prime = np.clip(p_prime, 0.0, 1.0)
    
    # 4. AMOSTRAGEM BINOMIAL (DERIVA GENÉTICA)
    k = np.random.binomial(2 * N, p_prime)    
    
    return k / (2 * N)

# --------------------------
# SIMULAÇÃO (USANDO O NOVO MODELO)
# --------------------------
trajectories = np.zeros((R, T))
fixation_times = np.full(R, np.nan)

for r in range(R):
    p = p0
    trajectories[r, 0] = p

    for t in range(1, T):
        p = wf_selection_next_gen_diploid(p, N, s, h)
        trajectories[r, t] = p

        # detecta fixação/perda
        if np.isnan(fixation_times[r]) and (p == 0 or p == 1):
            fixation_times[r] = t

        if p == 0 or p == 1:
            pass 

# --------------------------
# GRÁFICOS (mantidos)
# --------------------------
plt.figure(figsize=(10,5))
for r in range(R):
    plt.plot(trajectories[r], alpha=0.8)
plt.title(f"Cenário 2: Wright–Fisher (Deriva + Seleção Aditiva s={s}, N={N})")
plt.xlabel("Gerações")
plt.ylabel("Frequência Alélica p")
plt.ylim(0, 1)
plt.grid(alpha=0.3)
plt.show()
# ... (código para o histograma e prints)