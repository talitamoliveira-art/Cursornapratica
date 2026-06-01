# PRD (Product Requirement Document)

**Projeto:** Primeira aplicação em 7 dias — onboarding Free  
**Autor:** PM, squad Onboarding & Ativação  
**Status:** Draft para review semana 2 (Paulo / Ivy)  
**Última atualização:** 1 de junho de 2026  
**Fontes:** `analise-onboarding-arenacash.md` · `memo-estrategico-q2.md` · `organograma-arenacash.md`

---

## TL;DR (one-page)

| Campo | Conteúdo |
|-------|----------|
| **Hipótese falsificável** | Mais de 50% dos signups Free que não ativam em 30 dias abandonam entre o cadastro e a escolha do primeiro produto; um fluxo guiado com um único outcome (1ª aplicação mínima em renda fixa) reduz essa quebra. |
| **Métrica única de sucesso** | **Ativação Free em 30 dias** (% de signups Free com ≥1 aplicação em até 30 dias). |
| **Hoje → meta** | 22% (mar/26) → **30% até fim de abr/26** → **40% até fim do Q2** (Aposta 1, memo Ivy). |
| **Outcome do produto** | Usuário Free conclui a **primeira aplicação de R$50 (mín.) em renda fixa** em até **7 dias** após o signup. |
| **Fora de escopo Q2** | Redesign visual amplo, novos produtos, expansão geo, cripto-derivativos (memo Ivy). |

---

## Background

### Problem Statement

A ArenaCash fechou o Q1 com **78 mil signups** (+30% vs meta), mas **ativação caiu de 38% para 24%** no quarter — e no plano Free, de **35%** (out–dez/25) para **22%** (mar/26). **76–78%** dos cadastros Free não fazem a primeira aplicação em 30 dias.

Os dados semanais mostram aquisição **desacoplada** de conversão: signups no Q1 +32% vs out–dez, mas ativados +0,9%. Signups semanais sobem (~4,2k → ~7,5k/semana, W01→W13) enquanto ativação cai (34% → 24%). O gap Free vs Pro em março é **25 p.p.** (22% vs 47%) — o gargalo é a jornada pós-signup do Free, não o produto em geral.

**Efeitos downstream (leading indicators):** churn Free 4,3% → 7,0%; tickets +64% no Q1; NPS Free 50 → 38; LTV/CAC 4x → 1,6x; CAC R$120 → R$180 (memo Ivy).

**Inflexões a investigar:** W05→W06 (ativação Free 32% → 27%, tickets +44%); degrau março (22%, W10–W13).

### Market Opportunity

Não é oportunidade de **novo mercado** — é recuperação de eficiência do funil existente antes de escalar aquisição (Aposta 3: manter 25–28k signups/mês, CAC < R$160).

Em março, com ~6,9k signups Free/semana, **cada +1 p.p. de ativação ≈ 69 primeiras aplicações/semana**. Recuperar ~13 p.p. vs baseline out–dez equivale a centenas de ativações semanais adicionais, com impacto direto em churn, NPS e narrativa para Série B (runway 18 meses; radar de fundos até out/26).

### User Personas

| Persona | Contexto | Dor principal | Comportamento observado |
|---------|----------|---------------|-------------------------|
| **Investidor iniciante Free** | ~92% dos signups Q1; primeira experiência com investimentos | Não sabe o que fazer após o cadastro; catálogo amplo gera paralisia | Alta taxa de tickets pós-signup; abandono semana 1 |
| **Usuário Free “quase ativado”** | Abre o app, explora, não aplica | Incerteza sobre valor mínimo, produto “certo” e risco | Correlacionado ao pico W05→W06 em suporte |
| **Contraste: Pro** | Jornada com mais suporte/guidance implícito | Menor — ativação 47% em mar/26 | Referência de jornada, não escopo v1 deste PRD |

### Vision Statement

No Q2, o onboarding Free da ArenaCash deve ser **a menor distância possível entre cadastro e primeira aplicação real** — uma experiência guiada, confiável e mensurável, alinhada à cultura de obsessão por meio de funil que a CEO descreve no memo, sem sacrificar compliance nem escalar CAC enquanto o funil estiver furado.

### Product Origin

- **Offsite C-level (26/03):** leitura de tickets + dados → problema unânime de ativação/retenção pós-signup.
- **Análise do squad (mar/26):** confirmação quantitativa no plano Free e recomendação de iniciativa única “1ª aplicação em 7 dias”.
- **Expectativa Q2 (Ivy):** PRD enxuta + protótipo funcional na semana 4; uma hipótese falsificável e uma métrica de sucesso por experimento.

---

## Objectives

### SMART Goals

| # | Objetivo | Especificidade | Mensurável | Prazo |
|---|----------|----------------|------------|-------|
| 1 | Subir ativação Free (30d) | Fluxo guiado até 1ª aplicação RF R$50 | 22% → **30%** | Fim abr/26 |
| 2 | Atingir meta Q2 Ivy (Aposta 1) | Iterar sobre v1 + experimentos | **40%** ativação Free (30d) | Fim Q2/26 |
| 3 | Diagnosticar drop-off semana 1 | Cohort + funil de eventos W06 vs W10–W13 | Relatório com ≥2 causas ranqueadas | Semanas 1–2 abr |
| 4 | Entregar protótipo testável | Mobile (iOS/Android) fluxo feliz | Teste com ≥15 usuários | Semana 4 abr |
| 5 | Contribuir para Aposta 2 (churn) | Ativação como leading indicator | Churn semanal Free ≤ **5%** em abr | Guardrail |

### Key Performance Indicators (KPIs)

| Tipo | KPI | Baseline (mar/26) | Meta intermediária (abr) | Meta Q2 | Medição |
|------|-----|-------------------|--------------------------|---------|---------|
| **North star** | Ativação Free em 30d | 22% | **30%** | **40%** | Pedro Souza — cohort semanal por `signup_week` |
| Guardrail | Churn semanal Free | 7,0% | ≤ 5% | ~4% mensal | Dashboard squad + memo financeiro (Juliana) |
| Guardrail | Tickets/semana Free (onboarding) | 220 | ≤ ~180 | Estabilizar | Tagging Patrícia Viana + categorias |
| Guardrail | NPS Free | 38 | Não cair >2 pts | Recuperar tendência | Pesquisa trimestral + pulso pós-onboarding |
| Secundário | **Ativação em 7d** (novo) | TBD (instrumentar) | +8 p.p. vs controle | Alinhado à north star | Evento `first_application_completed` ≤ D7 |
| Secundário | Conclusão do fluxo guiado | — | ≥ 60% dos que iniciam | ≥ 70% | Funil in-app |

**Definição de ativação (inalterada):** signup Free com ≥1 aplicação (qualquer produto elegível) registrada em até 30 dias corridos após `account_created`.

**Definição de sucesso deste PRD (v1):** signup Free com ≥1 aplicação em **renda fixa**, valor ≥ **R$50**, em até **7 dias**.

### Qualitative Objectives

- Usuário iniciante descreve o próximo passo sem ambiguidade (“sei quanto aplicar e em quê”).
- Redução de tickets do tipo “como começo / qual produto escolher” (validar com Atendimento).
- Time interno consegue explicar a iniciativa em uma frase ligada à Aposta 1.

### Strategic Alignment

| Aposta (memo Ivy) | Como este PRD ataca |
|-------------------|---------------------|
| **Aposta 1:** Ativação 40% | Foco exclusivo no Free (~92% volume); meta em degraus 30% → 40% |
| **Aposta 2:** Churn 4% | Ativação como leading indicator; retenção mês 2 fora do v1 |
| **Aposta 3:** CAC < R$160, sem escalar topo | Growth pausa canais com ativação < 20% até ≥30% Free por 4 semanas |
| **Não prioridades Q2** | Sem redesign amplo; sem derivativos/geo |

**RICE (priorização da iniciativa):**

| Dimensão | Estimativa | Notas |
|----------|------------|-------|
| Reach | 9 | ~92% signups Free |
| Impact | 9 | −18 p.p. vs meta Q2; maior alavanca do squad |
| Confidence | 7 | Dados fortes; causa raiz semana 1 em validação |
| Effort | 5 | 1 sprint eng dedicado + design 70% Gabriela |
| **Score** | **11,3** | Iniciativa #1 do squad no Q2 |

### Risk Mitigation

| Risco | Mitigação |
|-------|-----------|
| Hipótese errada (drop-off não é escolha de produto) | Discovery semanas 1–2; não codificar antes do diagnóstico |
| Sprint desviado (derivativos, geo) | Acordo Diego: 1 sprint abril só Squad 1 |
| Canais Growth pioram mix | Beatriz pausa canais < 20% ativação |
| Compliance / valor mínimo RF | Alinhar com Larissa Ferraz (Squad 2) + Operações antes do build |
| Designer sobrecarregada | Gabriela 70% Squad 1; escopo visual mínimo (tokens DS v3) |
| Meta 30% em abr agressiva | Critério de sucesso do experimento vs rollback parcial |

---

## Features

### Core Features

**F1 — Fluxo guiado “Sua primeira aplicação” (Must)**

- Disparo: primeiro login pós-signup Free (ou retorno D0–D7 sem aplicação).
- Passos lineares (máx. 4 telas + confirmação):
  1. Boas-vindas + promessa única (“aplique R$50 em renda fixa em poucos minutos”).
  2. Educação mínima (1 parágrafo + selo de risco baixo; sem catálogo completo).
  3. Valor sugerido **R$50** (editável dentro de limites compliance).
  4. Confirmação + recibo emocional (“você já é investidor”).
- Saída alternativa: “Explorar depois” → home simplificada com CTA persistente até D7 ou ativação.

**F2 — Home Free pós-onboarding (Must)**

- Remover paralisia: **um** card hero “Continuar sua primeira aplicação” até conclusão ou D7.
- Demais produtos em segundo plano (acesso possível, não destaque).

**F3 — Instrumentação de funil (Must)**

- Eventos: `onboarding_started`, `onboarding_step_completed`, `amount_selected`, `application_submitted`, `first_application_completed`, `onboarding_dismissed`.
- Propriedades: `plan=free`, `signup_week`, `days_since_signup`, `product=renda_fixa`.

**F4 — Diagnóstico cohort semana 1 (Must — semanas 1–2)**

- Cruzar W06 vs W10–W13: onde abandonam (cadastro → KYC → home → escolha produto → aplicação).
- Cruzar com pico de tickets W05→W06.

**F5 — Notificações D1/D3/D6 (Should)**

- Push + e-mail apenas se fluxo não concluído; copy alinhada ao outcome único.
- Depende de CRM (Kayky Santana) — não bloqueia v1 do fluxo in-app.

**F6 — Variante educativa A/B (Could — pós v1)**

- Vídeo 15s vs texto estático no passo 2.

### User Benefits

- **Usuário:** caminho claro, menor ansiedade, primeira vitória financeira rápida.
- **Negócio:** mais ativados sem aumentar CAC; menos tickets de “como começo”; melhora LTV/CAC e narrativa Série B.
- **Suporte:** queda esperada em tickets de onboarding (guardrail ≤180/semana).

### Technical Specifications

| Área | Requisito |
|------|-----------|
| **Plataforma** | Mobile iOS/Android (Thiago Rocha + Fernanda Okada); API existente de aplicação RF (Squad 2) |
| **Feature flag** | Rollout 10% → 50% → 100% por cohort de signup; kill switch |
| **Integrações** | Core banking / B3 via Felipe Moura (plataforma) — sem nova integração no v1 |
| **Dados** | Pipeline Rafaela Ito; dashboards Pedro Souza |
| **Design** | Tokens `brand/red`, tipografia tabular para valores; sem redesign global (DS v3) |

### Feature Prioritization (MoSCoW)

| Prioridade | Itens |
|------------|-------|
| **Must** | F1, F2, F3, F4 |
| **Should** | F5 notificações |
| **Could** | F6 A/B educação |
| **Won't (Q2)** | Redesign visual amplo, escolha livre de primeiro produto, onboarding Pro, derivativos, geo |

### Future Enhancements

- Replicar padrão guiado para Pro (se gap persistir).
- Personalização por perfil de risco (pós 40% ativação).
- Integração com lifecycle CRM para retenção mês 2 (Aposta 2).
- Onboarding em web (se signup web > 15%).

---

## User Experience

### User Interface (UI) Design

- **Princípio:** legibilidade > decoração; número como herói; CTA coral ≤15% da tela (DS ArenaCash).
- **Entregável semana 4:** protótipo funcional Figma → build em staging (Gabriela Ferreira, 70% alocação).
- **Componentes:** botão primário `brand/red`, cards `surface/secondary`, feedback `semantic/success` na confirmação.

### User Journey

```mermaid
flowchart LR
  A[Signup Free] --> B[Login D0]
  B --> C{Já aplicou?}
  C -->|Não| D[Fluxo guiado F1]
  D --> E[Escolhe R$50 RF]
  E --> F[Confirma aplicação]
  F --> G[Ativado D0-D7]
  C -->|Sim| H[Home padrão]
  D -->|Explorar depois| I[Home F2 + CTA]
  I --> D
```

**Touchpoints críticos (hipótese):** cadastro → primeira home → escolha de produto (maior drop-off esperado).

### Usability Testing

| Fase | Método | Critério |
|------|--------|----------|
| Semana 4 | 15 entrevistas moderadas (5 iniciantes reais + 10 internos proxy) | ≥80% completam fluxo sem ajuda |
| Pós-launch | A/B 10% vs controle por 2 semanas | Ativação 7d +5 p.p. estatisticamente significativo |
| Contínuo | Heatmap nas 4 telas (se tooling disponível) | Drop < 20% entre passos consecutivos |

### Accessibility

- Contraste WCAG AA em textos e CTAs.
- Labels em inputs de valor; suporte a VoiceOver/TalkBack nos passos do fluxo.
- Tamanho mínimo de toque 44pt (padrão app existente).

### Feedback Loops

- Canal #squad-onboarding (Slack) com alerta semanal de KPIs.
- Sync quinzenal com Patrícia Viana (tags de ticket).
- Demo mensal (última sexta) com números north star + guardrails.

---

## Milestones

### Development Phases

| Fase | Semana (abr/26) | Entregáveis | Dono |
|------|-----------------|-------------|------|
| **Discovery** | 1–2 | Diagnóstico funil W06 vs W10–W13; validação hipótese | PM + Pedro |
| **Design** | 2–3 | Wire + protótipo Figma fluxo F1/F2 | Gabriela |
| **Build** | 3–5 | Sprint dedicado: F1+F2+F3+flag | Ricardo + squad eng |
| **Test** | 4 | Usability + staging | PM + Gabriela |
| **Launch** | 5–6 | Rollout 10% → 50% | PM + Pedro |
| **Evaluate** | 7–8 | Decisão scale/iterate; review Ivy/Paulo | PM |

### Critical Path

1. Alinhamento compliance valor mínimo RF (**Larissa / Operações**) → bloqueia F1.
2. Instrumentação F3 antes do rollout → bloqueia medição.
3. Capacidade eng abril (**Diego / Ricardo**) → bloqueia build.

### Review Points

| Data | Audiência | Formato | Critério de go |
|------|-----------|---------|----------------|
| Semana 2 | Paulo, Ivy | ≤10 slides + este PRD (TL;DR) | Hipótese + protótipo plano aprovados |
| Semana 4 | Squad + CPO | Demo protótipo funcional | Usability OK |
| Fim abr | C-level | One-page resultados | Ativação Free ≥ 28% trending to 30% |

### Launch Plan

- **Rollout:** feature flag por cohort; monitorar guardrails diários na primeira semana.
- **Growth:** Beatriz confirma pausa de canais < 20% ativação (lista TBD com Rafaela).
- **Suporte:** briefing 1-pager para N1 (Patrícia) com FAQ do novo fluxo.
- **Comms internas:** demo mensal + post no Slack #geral.

### Post-Launch Evaluation

- **4 semanas consecutivas** com ativação Free ≥ 30% → sinal verde para não restringir aquisição (Aposta 3).
- Se < 28% em 4 semanas: post-mortem, iterar passo 2 (educação) ou valor sugerido, manter guardrails.

---

## Technical Requirements

### Tech Stack

- App mobile existente (React Native — stack do case).
- Backend Squad 1 (André Pimentel) + endpoints RF Squad 2.
- Analytics: pipeline existente (Rafaela Ito).

### System Architecture

- **BFF/squad API:** orquestra estado `onboarding_guided_v1` por usuário.
- **Serviço de aplicação RF:** reutilizado; sem duplicação de lógica de ordem.
- **Experimentation:** feature flag service (plataforma) + eventos para warehouse.

### Security Measures

- Fluxo respeita KYC já aprovado; não antecipar etapas regulatórias.
- Valor mínimo e limites de aplicação validados server-side.
- Sem armazenamento de dados sensíveis adicionais no fluxo guiado.

### Performance Metrics

- Tempo de carregamento por tela < 2s (p95).
- Taxa de erro em submissão de aplicação < 1%.
- Uptime do fluxo guiado ≥ 99,5% durante rollout.

### Integration Requirements

| Sistema | Squad / contato | Uso |
|---------|-----------------|-----|
| Catálogo RF | Investimentos (Larissa) | Produto default do fluxo |
| CRM / push | Growth (Kayky) | F5 notificações |
| Atendimento | Operações (Patrícia) | Tags e FAQ |
| Dados | Pedro Souza + Rafaela Ito | KPIs e funil |

---

## Dependências e pedidos à liderança

| Stakeholder | Pedido | Prazo |
|-------------|--------|-------|
| **Diego (CTO)** | 1 sprint abril dedicado ao Squad 1, sem desvio | Planning semana 1 |
| **Beatriz (CMO)** | Pausar canais com ativação < 20% | Imediato |
| **Larissa (PM Investimentos)** | Validar produto RF default e copy de risco | Semana 1 |
| **Paulo (CPO)** | Priorização confirmada vs outros squads | Semana 1 |
| **Ivy (CEO)** | Review semana 2 (≤10 slides) | Semana 2 |

---

## Apêndice — experimento v1

| Campo | Valor |
|-------|-------|
| Nome | `guided_first_application_v1` |
| População | Signups Free, Brasil, mobile |
| Controle | Onboarding atual |
| Tratamento | F1 + F2 |
| Métrica primária | Ativação Free 30d (cohort) |
| Métrica operacional | Ativação em 7d (RF ≥ R$50) |
| Duração mínima | 2 semanas / ~10k signups por braço |
| Critério de ship | +5 p.p. ativação 7d (p < 0,05) e guardrails estáveis |

---

*Documento gerado a partir da análise de onboarding e do memo estratégico Q2. Não há `product-strategy-onboarding-arenacash.md` no repositório — recomenda-se criá-lo se o escopo do squad expandir além desta iniciativa.*
