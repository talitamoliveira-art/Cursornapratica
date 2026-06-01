# Análise de onboarding — Arena Cash (Q1 → Q2 2026)

**Autor:** PM, squad Onboarding & Ativação  
**Fontes:** `memo-estrategico-q2.md` (Ivy Leitão, 30/03/2026) · `dados-semanais-arenacash.csv`  
**Escopo:** plano Free (~92% dos signups no Q1); Pro como contraste.

---

## Respostas executivas

### 1. Qual é a principal oportunidade ou problema que os dados revelam?

**O problema central é a quebra do meio do funil no plano Free — não a aquisição.**

O memo da Ivy confirma: signups superaram a meta no Q1 (+30%), mas **76 em cada 100 cadastros não fazem a primeira aplicação em 30 dias** (ativação de 24% no quarter). Os dados semanais mostram *quando* e *onde* isso acelerou:

| Período | Taxa de ativação (Free, ponderada) | Churn semanal médio (Free) | Tickets/semana (Free) |
|---------|-----------------------------------|----------------------------|------------------------|
| Out–Dez/2025 | **35,3%** (19.154 / 54.200 signups) | 4,23% | ~103 |
| Jan–Mar/2026 | **26,5%** (18.917 / 71.400 signups) | 5,92% | ~169 |

A queda é estrutural e mensal:

| Mês | Ativação total (Free + Pro) | Ativação Free |
|-----|----------------------------|---------------|
| Dez/2025 | 36,4% | 35,0% |
| Jan/2026 | 34,1% | 32,0% |
| Fev/2026 | 29,1% | 27,0% |
| Mar/2026 | **24,2%** | **22,0%** |

Enquanto isso, **signups combinados sobem** de ~4,2 mil/semana (2026-W01) para ~7,5 mil/semana (2026-W13), mas a taxa de ativação cai de 34% para 24% na mesma janela. Estamos enchendo o topo do funil e perdendo usuários antes da primeira aplicação.

**Contraste Free vs. Pro (mar/2026):** ativação Free **22,0%** vs. Pro **47,0%** (gap de **25 p.p.**). O gargalo está na jornada pós-signup do Free, não no produto em geral.

**Sinais correlatos:** NPS Free **50 → 38** (W40 → W13); DAU/MAU Free **25,0% → 22,7%**; tickets Free **80 → 220/semana** (+175% de W40 a W13).

**Oportunidade:** recuperar os **~13 p.p.** de ativação perdidos no Free (35% em dez → 22% em mar). Em março, com ~6,9 mil signups Free/semana, cada ponto de volta ≈ **69 primeiras aplicações/semana** — alinhado à Aposta 1 do Q2 (meta **40%**).

---

### 2. Qual métrica está mais fora do esperado e por quê?

**Taxa de ativação do plano Free em março/2026 (22%, semanas W10–W13).**

| Referência | Ativação Free |
|------------|---------------|
| Baseline out–dez/25 | 35,3% |
| Meta Q2 (memo Ivy) | **40%** |
| Real mar/26 (W10–W13) | **22,0%** |
| Gap vs. baseline | **−13 p.p.** |
| Gap vs. meta Q2 | **−18 p.p.** |

Em março, **75,8% dos signups não ativam em 30 dias** (22.749 de 30.000 signups Free + Pro; no Free sozinho: **21.372 de 27.400**, ou **78%**).

**Por quê (sustentado pelos dados):**

1. **Aquisição desacoplada de conversão** — signups no Q1 somam **78 mil** (+32% vs. 59 mil no out–dez), mas ativados no Q1 são **22.328** (+0,9% vs. 22.128). Growth trouxe volume; onboarding não acompanhou.

2. **Dois degraus de queda no Free** — de **35%** (out–dez) para **32%** (jan, W01–W05); depois **−5 p.p.** em uma semana (**32% → 27%**, W05→W06, fev) e novo degrau **27% → 22%** em março (W10+).

3. **Consequências downstream** — churn Free sobe de **4,3%** (dez) para **7,0%** (mar); tickets Free disparam **+64%** na média do Q1 (103 → 169/semana); NPS Free cai **12 pontos**. Padrão coerente com o diagnóstico da offsite (usuários perdidos pós-signup).

Churn (~6,8% mensal no memo) e LTV/CAC (1,6x) são **efeitos**; **ativação Free** é o leading indicator mais desalinhado e acionável pelo squad.

---

### 3. Qual recomendação você daria à liderança com base nesses números?

**Priorizar uma iniciativa única de “primeira aplicação em 7 dias” no plano Free**, com meta intermediária de **30% de ativação em 30 dias até fim de abril** — caminho para os **40%** do Q2.

#### A. Diagnosticar o drop-off na semana 1 (semanas 1–2)

Cruzar cohorts **W06** (27% ativação Free) vs. **W10–W13** (22%) com o pico de tickets (+53 tickets/semana só de W05→W06). Hipótese falsificável: *“>50% dos que não ativam abandonam entre cadastro e escolha do primeiro produto.”*

#### B. Redesenhar onboarding Free em torno de um único outcome (semanas 2–4)

PRD enxuta + protótipo funcional (expectativa Ivy): fluxo guiado até primeira aplicação mínima (ex.: R$50 em renda fixa). Escopo limitado ao que move ativação — sem redesign visual amplo (fora de prioridade no memo).

#### C. Uma métrica única de sucesso por experimento

| Tipo | Métrica | Hoje | Meta intermediária | Meta Q2 |
|------|---------|------|--------------------|---------|
| North star | Ativação Free em 30d | 22% (mar) | 30% (abr) | 40% |
| Guardrail | Churn semanal Free | 7,0% (mar) | ≤ 5% | ~4% mensal |
| Guardrail | Tickets/semana Free | 220 (mar) | ≤ ~180 | estabilizar |

**Não escalar aquisição** até ativação Free ≥ 30% por 4 semanas consecutivas (Aposta 3: manter CAC < R$160 sem furar o funil).

#### Pedidos à liderança

1. **Eng (Diego):** 1 sprint dedicado do squad em abril, sem desvio para derivativos ou expansão geo.  
2. **Growth (Beatriz):** pausar canais com ativação < 20% até estabilizar onboarding.  
3. **Review Ivy/Paulo (semana 2):** ≤10 slides — hipótese, números acima, protótipo.

---

## Anexo — números de referência (dataset)

- **Q1/26 signups totais:** 78.000 · **ativados:** 22.328 · **taxa ponderada:** 28,6% (memo: 24% no fechamento do quarter).  
- **Inflexão W05→W06 (Free):** ativação 32% → 27% (−5 p.p.); tickets 120 → 173 (+44%).  
- **Pro mar/26:** ativação 47% (era 64% em nov/25) — também caiu, mas o volume é dominado pelo Free.

*Próximo passo sugerido:* usar esta análise como base para dashboard de cohort e PRD do novo fluxo de onboarding.
