/* Utilitários Chart.js — paleta ArenaCash */
const CHART_COLORS = {
  red: '#FF494C',
  redArea: 'rgba(255, 73, 76, 0.1)',
  black: '#0A0A0A',
  neutral: '#7A7A7A',
  neutralLine: '#D1D1D1',
  info: '#2870E0',
  warning: '#E08A1E',
  success: '#1FA05B',
  error: '#D93434',
};

if (typeof Chart !== 'undefined') {
  Chart.defaults.font.family = "'Inter', system-ui, sans-serif";
  Chart.defaults.font.size = 12;
  Chart.defaults.color = '#7A7A7A';
}

function baseScales(yTitle) {
  return {
    x: {
      grid: { color: CHART_COLORS.neutralLine, drawBorder: false },
      ticks: { maxRotation: 45, minRotation: 0 },
    },
    y: {
      grid: { color: CHART_COLORS.neutralLine, drawBorder: false },
      title: yTitle ? { display: true, text: yTitle, color: '#333' } : undefined,
    },
  };
}

function percentScale(max = 45) {
  const s = baseScales('%');
  s.y.min = 0;
  s.y.max = max;
  s.y.ticks = { callback: (v) => v + '%' };
  return s;
}

function annotationLinePlugin() {
  return {
    id: 'arenacashAnnotations',
    afterDraw(chart, _args, opts) {
      const lines = opts?.lines || [];
      const { ctx, chartArea, scales } = chart;
      lines.forEach((line) => {
        const y = scales.y.getPixelForValue(line.value);
        if (y < chartArea.top || y > chartArea.bottom) return;
        ctx.save();
        ctx.strokeStyle = line.color || CHART_COLORS.neutral;
        ctx.setLineDash(line.dash || [6, 4]);
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(chartArea.left, y);
        ctx.lineTo(chartArea.right, y);
        ctx.stroke();
        ctx.fillStyle = line.color || CHART_COLORS.neutral;
        ctx.font = '11px Inter, sans-serif';
        ctx.fillText(line.label, chartArea.left + 4, y - 6);
        ctx.restore();
      });
    },
  };
}

if (typeof Chart !== 'undefined') {
  Chart.register(annotationLinePlugin());
}

function lineChart(canvasId, labels, datasets, options = {}) {
  const ctx = document.getElementById(canvasId);
  if (!ctx || typeof Chart === 'undefined') return null;
  return new Chart(ctx, {
    type: 'line',
    data: { labels, datasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: 'index', intersect: false },
      plugins: {
        legend: {
          position: 'bottom',
          labels: { boxWidth: 12, padding: 16 },
        },
        arenacashAnnotations: { lines: options.annotationLines || [] },
        tooltip: {
          backgroundColor: CHART_COLORS.black,
          titleColor: '#fff',
          bodyColor: '#fff',
          padding: 12,
        },
      },
      scales: options.scales || percentScale(),
      ...options.chartOptions,
    },
  });
}

function barChart(canvasId, labels, datasets, options = {}) {
  const ctx = document.getElementById(canvasId);
  if (!ctx || typeof Chart === 'undefined') return null;
  return new Chart(ctx, {
    type: 'bar',
    data: { labels, datasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { position: 'bottom', labels: { boxWidth: 12 } },
        tooltip: { backgroundColor: CHART_COLORS.black },
      },
      scales: options.scales || baseScales(),
    },
  });
}

function horizontalBarChart(canvasId, labels, data, color = CHART_COLORS.red) {
  const ctx = document.getElementById(canvasId);
  if (!ctx || typeof Chart === 'undefined') return null;
  return new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        data,
        backgroundColor: color,
        borderRadius: 6,
        barThickness: 18,
      }],
    },
    options: {
      indexAxis: 'y',
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { grid: { color: CHART_COLORS.neutralLine } },
        y: { grid: { display: false } },
      },
    },
  });
}

function setFooterSource(id, key) {
  const el = document.getElementById(id || 'footer-source');
  if (el && ARENACASH_DATA.fontes[key]) {
    el.textContent = 'Fonte dos dados: ' + ARENACASH_DATA.fontes[key];
  }
}

function setActiveNav(page) {
  document.querySelectorAll('.site-nav a').forEach((a) => {
    const match = a.getAttribute('data-page') === page;
    if (match) a.setAttribute('aria-current', 'page');
    else a.removeAttribute('aria-current');
  });
}
