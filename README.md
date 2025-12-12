## 🧬 README: Modelagem da Seleção Flutuante Sazonal em Populações Finitas

Este repositório contém o código-fonte em Python para o projeto da disciplina de Biologia Evolutiva (BIO III), focado na modelagem e simulação do impacto da **Seleção Flutuante Sazonal** em populações de tamanho finito.

O projeto compara o comportamento da frequência alélica em três cenários, utilizando os Algoritmos baseados no Modelos de Wright-Fisher (WF) discretos e contínuos (SDE).

### 📁 Estrutura dos Arquivos

| Arquivo | Cenário Modelado | Metodologia |
| :--- | :--- | :--- |
| `Deriva Pura.py` | Cenário 1: Deriva Genética Pura | WF Discreto (Amostragem Binomial) |
| `Deriva + Selecao.py` | Cenário 2: Deriva com Seleção Constante | WF Discreto (Seleção Determinística + Binomial) |
| `Deriva + SF - Euler.py` | Cenário 3: Deriva com Seleção Flutuante | WF Contínuo (SDE resolvida por Euler-Maruyama) |

### 🔬 1. Metodologia de Simulação (Extensão Não-Trivial)

#### 1.1. Modelos Discretos (Cenários 1 e 2)

Os códigos `Deriva Pura.py` e `Deriva + Selecao.py` implementam o modelo clássico de Wright-Fisher de tempo discreto. A estocasticidade da **Deriva Genética** é simulada em cada geração pelo processo de **Amostragem Binomial**.

No cenário com Seleção, a frequência esperada após a seleção ($p'$) é calculada deterministicamente antes da amostragem, usando a fórmula baseada em *fitness* genotípicos.

#### 1.2. Modelo Contínuo (Cenário 3 - Seleção Flutuante)

O código `Deriva + SF - Euler.py` implementa a extensão, migrando o WF para o tempo contínuo via **Aproximação de Difusão**, que está presente na literatura.

  * **Equação:** É utilizada a Equação Diferencial Estocástica (SDE), que separa as forças em um termo de *Drift* (Seleção, $\mathbf{s(t)}$ senoidal) e um termo de *Difusão* (Deriva, $\propto 1/\sqrt{2N}$).
  * **Resolução:** A solução da SDE a cada passo de tempo é realizada usando o **Método de Euler-Maruyama**.

### ⚙️ 2. Como Executar e Alterar Parâmetros ($N$)

Todos os códigos utilizam a biblioteca `numpy` e `matplotlib` para a simulação e visualização.

Para executar os códigos para diferentes tamanhos populacionais ($N$), é necessário **alterar manualmente o valor da variável `N`** (ou `N = 10.0` no código SDE) na seção `PARÂMETROS DA SIMULAÇÃO` do respectivo arquivo.

| Valor de $N$ | Implicação Biológica |
| :--- | :--- |
| **`N = 10`** | Deriva Genética Dominante (Máximo Ruído) |
| **`N = 100`** | Deriva e Seleção em Balanço |
| **`N = 1000`** | Seleção Forte, Deriva Fraca |
| **`N = 10000`** | Seleção Determinística (Ruído Mínimo) |

**Exemplo de Alteração (em qualquer arquivo):**

```python
# --------------------------
# PARÂMETROS DA SIMULAÇÃO
# --------------------------
N = 1000           # <-- Mude este valor para N = 10, 100, 1000, ou 10000
T = 200
R = 15
p0 = 0.5
# ...
```

A execução de cada arquivo Python (`python nome_do_arquivo.py`) irá gerar os gráficos das trajetórias e as saídas numéricas para o $N$ definido.
