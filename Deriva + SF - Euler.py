import numpy as np
import matplotlib.pyplot as plt

# --------------------------
# PARÂMETROS GERAIS (Mantidos)
# --------------------------
N = 10.0
T = 200
R = 10
p0 = 0.5
S_AMP = 0.05
S_PERIOD = 40
S_CONST = 0.05
DT = 1.0 

# --------------------------
# FUNÇÕES DE SELEÇÃO E SDE (Mantidas)
# --------------------------
def s_flutuante(t, S_AMP, S_PERIOD):
    return S_AMP * np.sin(2 * np.pi * t / S_PERIOD)

def sde_next_gen(p, N, t, s_coeff):
    drift = s_coeff * p * (1 - p)
    # A função np.maximum(0.0, ...) já protege contra raiz de negativo
    diffusion = np.sqrt(np.maximum(0.0, p * (1 - p)) / (2.0 * N))
    stochastic_term = diffusion * np.sqrt(DT) * np.random.normal(0.0, 1.0)
    p_next = p + drift * DT + stochastic_term
    p_next = np.clip(p_next, 0.0, 1.0) # Clipagem final
    return p_next

# --------------------------
# SIMULAÇÃO DOS TRÊS CENÁRIOS (Corrigida)
# --------------------------

def run_simulation_sde(N, S_AMP, S_PERIOD, S_CONST=0.0):
    trajectories = np.zeros((R, T))
    fixation_times = np.full(R, np.nan)
    
    for r in range(R):
        p = p0
        trajectories[r, 0] = p
        t_current = 0.0 
        
        for t_step in range(1, T):
            
            # 1. CHECAGEM DE ABSORÇÃO (CORREÇÃO ESSENCIAL)
            # Se a frequência já atingiu o estado absorvente, TRAVAMOS o valor
            if p == 0.0 or p == 1.0:
                trajectories[r, t_step] = p # Mantém o valor travado no array
                if np.isnan(fixation_times[r]):
                    fixation_times[r] = t_step - 1 # Marca o tempo na geração anterior
                t_current += DT
                continue # Pula o cálculo SDE e vai para o próximo passo de tempo

            # 2. DETERMINAÇÃO DO COEFICIENTE DE SELEÇÃO
            if S_AMP > 0: # Cenário Flutuante
                s_t = s_flutuante(t_current, S_AMP, S_PERIOD)
            elif S_CONST != 0: # Cenário Constante
                s_t = S_CONST
            else: # Cenário Neutro (Deriva Pura)
                s_t = 0.0
                
            # 3. SOLUÇÃO DA PRÓXIMA GERAÇÃO VIA SDE
            p = sde_next_gen(p, N, t_current, s_t)
            
            trajectories[r, t_step] = p
            t_current += DT 

            # 4. Checagem de fixação para registro de tempo (opcionalmente)
            if np.isnan(fixation_times[r]) and (p == 0.0 or p == 1.0):
                fixation_times[r] = t_step 
                
    return trajectories, fixation_times

# Execução dos 3 Cenários (Com a nova lógica de absorção)
traj_flutuante_sde, fix_flutuante_sde = run_simulation_sde(N, S_AMP, S_PERIOD)
traj_neutro_sde, fix_neutro_sde = run_simulation_sde(N, 0.0, 0.0)
traj_constante_sde, fix_constante_sde = run_simulation_sde(N, 0.0, 0.0, S_CONST)

# --------------------------
# 3. GERAÇÃO DOS GRÁFICOS DE COMPARAÇÃO (Mantidos)
# --------------------------

# Curva de Referência Sazonal (Linha Pontilhada Vermelha)
t_vec = np.arange(0, T)
sazonal_ref = p0 + S_AMP * np.sin(2 * np.pi * t_vec / S_PERIOD) * 0.4 

# --- PLOT 1: FLUTUANTE vs. NEUTRO (Deriva Pura) ---
plt.figure(figsize=(12, 5))

# Fundo Cinza (Deriva Pura)
for r in range(R):
    plt.plot(traj_neutro_sde[r], color='gray', alpha=0.3, linewidth=1) 

# Linhas de Seleção Flutuante
for r in range(R):
    plt.plot(traj_flutuante_sde[r], color='blue', alpha=0.8, linewidth=1.5) 
    
# Curva Senoidal (Referência Teórica)
plt.plot(t_vec, sazonal_ref, color='red', linestyle='--', linewidth=2, label="Referência Sazonal")

plt.title(f"SDE: Seleção Flutuante (Azul) vs. Deriva Pura (Cinza) - N={int(N)} ")
plt.xlabel("Gerações")
plt.ylabel("Frequência Alélica p")
plt.ylim(0, 1)
plt.legend(loc='lower left')
plt.grid(alpha=0.3)
plt.show()

# --- PLOT 2: FLUTUANTE vs. CONSTANTE ---
plt.figure(figsize=(12, 5))

# Fundo Cinza (Seleção Constante)
for r in range(R):
    plt.plot(traj_constante_sde[r], color='gray', alpha=0.3, linewidth=1) 

# Linhas de Seleção Flutuante
for r in range(R):
    plt.plot(traj_flutuante_sde[r], color='blue', alpha=0.8, linewidth=1.5) 

# Curva Senoidal (Referência Teórica)
plt.plot(t_vec, sazonal_ref, color='red', linestyle='--', linewidth=2, label="Referência Sazonal")

plt.title(f"SDE: Seleção Flutuante (Azul) vs. Seleção Constante (Cinza) - N={int(N)}")
plt.xlabel("Gerações")
plt.ylabel("Frequência Alélica p")
plt.ylim(0, 1)
plt.legend(loc='upper left')
plt.grid(alpha=0.3)
plt.show()

# --------------------------
# 4. SAÍDAS NUMÉRICAS (Mantidas)
# --------------------------
def analyze_fixation_sde(fixation_times, R):
    valid_times = fixation_times[~np.isnan(fixation_times)]
    num_fixed = len(valid_times)
    prob_fix_loss = num_fixed / R
    mean_time = np.mean(valid_times) if num_fixed > 0 else np.nan
    return prob_fix_loss, mean_time

prob_flutuante, tempo_flutuante = analyze_fixation_sde(fix_flutuante_sde, R)

print("\n" + "="*50)
print("ANÁLISE DE RESULTADOS (SDE - N=10)")
print("="*50)
print(f"Probabilidade de Fixação/Perda (Flutuante): {prob_flutuante:.2f}")
print(f"Tempo Médio até Fixação/Perda (Flutuante): {tempo_flutuante:.1f} gerações (Trajetórias completadas)")
print(f"O restante das trajetórias ({1-prob_flutuante:.2f}) se manteve em polimorfismo.")