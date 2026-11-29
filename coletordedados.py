"""Script de reprodução das análises do artigo, a partir da planilha exportada do Google Forms (63 respostas).
Uso:  python analise.py caminho/da/planilha.xlsx"""
import sys
import numpy as np, pandas as pd
from scipy import stats

ARQUIVO = sys.argv[1] if len(sys.argv) > 1 else "respostas.xlsx"
df = pd.read_excel(ARQUIVO)
d = df[df.iloc[:, 1] != "Mais de 24 Anos"].copy()          # critério etário: 14 a 24 anos
print("Respostas:", len(df), "| excluídas (>24 anos):", len(df) - len(d), "| válidas:", len(d))

# 16 colunas de tarefas (posições na planilha); as colunas 27 e 29 são só de experiência prévia
ITENS = [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 30, 31, 32, 33]
# 1 = primeira (melhor) categoria; 0,5 = "alguma dificuldade / algumas tarefas / algumas orientações /
# já vi / tenho uma ideia / já ouvi falar / conheço, mas tenho dificuldade"; 0 = demais
PARCIAL = {"Sim, mas tenho algumas dificuldades", "Sim, mas com alguma dificuldade", "Consigo com algumas orientações",
           "Consigo algumas dessas tarefas", "Sim, mas às vezes tenho dificuldade", "Sei fazer algumas",
           "Já vi, mas não sei exatamente o que significa", "Tenho uma ideia, mas não sei explicar a diferença",
           "Consigo, mas tenho alguma dificuldade", "Consigo fazer algumas dessas tarefas", "Consigo com alguma dificuldade",
           "Já ouvi falar, mas não sei utilizar", "Conheço, mas tenho dificuldade"}
def pontua(c):
    topo = d.iloc[:, c].value_counts().index[0]
    return d.iloc[:, c].map(lambda s: 1.0 if s == topo else (0.5 if s in PARCIAL else 0.0))
S = pd.concat([pontua(c) for c in ITENS], axis=1)
d["indice"] = S.sum(axis=1) / len(ITENS) * 100
print(f"Índice: média {d.indice.mean():.1f}; DP {d.indice.std():.1f}; mediana {d.indice.median():.1f}; 100 pontos: {(d.indice==100).sum()}")
k = S.shape[1]
print(f"α de Cronbach = {k/(k-1)*(1-S.var(ddof=1).sum()/S.sum(axis=1).var(ddof=1)):.2f}")

ORDEM = {"de 1 a 3 horas": 0, "de 3 a 5 horas": 1, "de 5 a 8 horas": 2, "mais de 8 horas": 3}   # exclui "Não sei informar"
d["t"] = d.iloc[:, 7].astype(str).str.lower().str.strip(". ").map(ORDEM)
m = d.t.notna()
r, p = stats.spearmanr(d.t[m], d.indice[m]); n = int(m.sum())
z, se = np.arctanh(r), 1.06 / np.sqrt(n - 3)
print(f"Spearman: ρ = {r:.3f}; p = {p:.3f}; n = {n}; IC95% = [{np.tanh(z-1.96*se):.2f}; {np.tanh(z+1.96*se):.2f}]")
print(d[m].groupby("t").indice.agg(["count", "mean", "median"]).round(1))
print("Kruskal-Wallis entre faixas: H = %.2f; p = %.3f" % stats.kruskal(*[g.indice.values for _, g in d[m].groupby("t")]))

acesso = d.iloc[:, 5].astype(str)
sem = acesso.str.startswith("Não tenho")
m2 = m & ~sem
r2, p2 = stats.spearmanr(d.t[m2], d.indice[m2]); print(f"Sensibilidade sem 'sem acesso': ρ = {r2:.3f}; p = {p2:.3f}; n = {int(m2.sum())}")
prop = acesso.str.startswith("Sim, tenho um próprio")
print("Computador próprio:\n", d.groupby(np.where(prop, "próprio", "sem próprio")).indice.agg(["count", "mean", "median"]).round(1))
print("Mann-Whitney p = %.3f" % stats.mannwhitneyu(d.indice[prop], d.indice[~prop]).pvalue)
print("Sem acesso (n=%d): média %.1f" % (sem.sum(), d.indice[sem].mean()))
print("Posse de computador próprio por faixa de tempo:\n", pd.crosstab(d.t, prop))
