/**
 * Dados derivados de:
 * - case arenacash/dados-semanais-arenacash.csv
 * - case arenacash/dados-quarter-q1.csv
 * - case arenacash/atendimento-resumo-semanal.csv
 * - case arenacash/atendimento-q1.csv (agregação Onboarding)
 */
const ARENACASH_DATA = {
  meta: {
    periodo: '2025-W40 → 2026-W13',
    analise: 'documents/analise-onboarding-arenacash.md',
  },

  weekly: {
    labels: [
      'W40', 'W41', 'W42', 'W43', 'W44', 'W45', 'W46', 'W47', 'W48',
      'W49', 'W50', 'W51', 'W52', 'W01', 'W02', 'W03', 'W04', 'W05',
      'W06', 'W07', 'W08', 'W09', 'W10', 'W11', 'W12', 'W13',
    ],
    free: {
      signups: [
        3135, 3465, 3300, 3300, 3300, 4416, 4784, 4600, 4600,
        4632, 5018, 4825, 4825, 3838, 4242, 4040, 4040, 4040,
        5712, 6188, 5950, 5950, 6576, 7124, 6850, 6850,
      ],
      ativacao: [
        35, 35, 35, 35, 35, 36, 36, 36, 36,
        35, 35, 35, 35, 32, 32, 32, 32, 32,
        27, 27, 27, 27, 22, 22, 22, 22,
      ],
      churn: [
        4.18, 4.18, 4.18, 4.18, 4.18, 4.21, 4.21, 4.21, 4.21,
        4.3, 4.3, 4.3, 4.3, 5.0, 5.0, 5.0, 5.0, 5.0,
        5.99, 5.99, 5.99, 5.99, 7.0, 7.0, 7.0, 7.0,
      ],
      tickets: [
        80, 88, 84, 84, 84, 107, 116, 111, 111,
        115, 125, 120, 120, 114, 126, 120, 120, 120,
        173, 187, 180, 180, 211, 229, 220, 220,
      ],
      nps: [
        50, 50, 50, 50, 50, 51, 51, 51, 51,
        49, 49, 49, 49, 45, 45, 45, 45, 45,
        42, 42, 42, 42, 38, 38, 38, 38,
      ],
      dauMau: [
        25.0, 25.0, 25.0, 25.0, 25.0, 25.3, 25.3, 25.3, 25.3,
        25.5, 25.5, 25.5, 25.5, 24.4, 24.4, 24.4, 24.4, 24.4,
        23.5, 23.5, 23.5, 23.5, 22.7, 22.7, 22.7, 22.7,
      ],
    },
    pro: {
      ativacao: [
        62, 62, 62, 62, 62, 64, 64, 64, 64,
        60, 60, 60, 60, 58, 58, 58, 58, 58,
        52, 52, 52, 52, 47, 47, 47, 47,
      ],
    },
    marcos: [
      { week: 'W06', label: 'Queda −5 p.p.' },
      { week: 'W10', label: 'Março 22%' },
    ],
  },

  monthly: {
    labels: ['Out/25', 'Nov/25', 'Dez/25', 'Jan/26', 'Fev/26', 'Mar/26'],
    free: {
      signups: [16500, 18400, 19300, 20200, 23800, 27400],
      ativacao: [35.0, 36.0, 35.0, 32.0, 27.0, 22.0],
      churn: [4.2, 4.3, 4.3, 5.0, 6.0, 7.0],
      tickets: [420, 445, 480, 600, 720, 880],
      nps: [50, 51, 49, 45, 42, 38],
    },
    pro: {
      ativacao: [62.0, 64.0, 60.0, 58.0, 52.0, 47.0],
    },
    total: {
      ativacao: [37.2, 38.2, 36.4, 34.1, 29.1, 24.2],
    },
  },

  periodos: {
    outDez: { label: 'Out–Dez/25', ativacaoFree: 35.3, churnFree: 4.23, ticketsSemana: 103 },
    janMar: { label: 'Jan–Mar/26', ativacaoFree: 26.5, churnFree: 5.92, ticketsSemana: 169 },
  },

  metas: {
    baselineFree: 35.3,
    metaQ2: 40,
    metaIntermediaria: 30,
    realMar: 22,
  },

  support: {
    resumoSemanal: {
      labels: ['W01', 'W02', 'W03', 'W04', 'W05', 'W06', 'W07', 'W08', 'W09', 'W10', 'W11', 'W12', 'W13'],
      tickets: [11, 13, 11, 12, 14, 19, 15, 24, 18, 22, 28, 28, 23],
      csat: [3.38, 3.36, 3.4, 3.29, 3.29, 4.0, 3.44, 3.59, 3.46, 3.71, 3.5, 2.71, 3.08],
      tempoHoras: [3.94, 29.45, 16.83, 28.12, 3.91, 2.67, 3.79, 4.8, 3.24, 18.51, 7.4, 4.73, 5.2],
    },
    categoriasQ1: [
      { categoria: 'Onboarding', count: 62, pct: 28 },
      { categoria: 'Dúvida de produto', count: 35, pct: 16 },
      { categoria: 'Bug técnico', count: 28, pct: 13 },
      { categoria: 'Cancelamento / Churn', count: 27, pct: 12 },
      { categoria: 'KYC / Compliance', count: 22, pct: 10 },
      { categoria: 'Outros', count: 47, pct: 21 },
    ],
  },

  fontes: {
    funil: 'dados-semanais-arenacash.csv · memo-estrategico-q2.md',
    mensal: 'dados-quarter-q1.csv',
    planos: 'dados-semanais-arenacash.csv (mar/2026) · dados-quarter-q1.csv',
    suporte: 'dados-semanais-arenacash.csv · atendimento-resumo-semanal.csv · atendimento-q1.csv',
    index: 'analise-onboarding-arenacash.md · datasets acima',
  },
};
