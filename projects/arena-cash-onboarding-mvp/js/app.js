(function () {
  'use strict';

  const STEPS = ['home', 'welcome', 'education', 'amount', 'confirm', 'success', 'home-deferred'];
  const FLOW_STEPS = ['welcome', 'education', 'amount', 'confirm'];
  let currentStep = 'home';
  let lastFlowStep = 'welcome';
  let selectedAmount = 50;

  const screens = document.querySelectorAll('.screen');
  const amountInput = document.getElementById('amount-input');
  const confirmAmountEl = document.getElementById('confirm-amount');
  const successAmountEl = document.getElementById('success-amount');
  const chips = document.querySelectorAll('.chip');

  function formatCurrency(value) {
    return value.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  function updateProgress(step) {
    const idx = FLOW_STEPS.indexOf(step);
    document.querySelectorAll('.progress__dot').forEach((dot, i) => {
      dot.classList.toggle('is-active', i === idx);
      dot.classList.toggle('is-done', i < idx);
    });
  }

  function showScreen(step) {
    if (!STEPS.includes(step)) return;
    currentStep = step;
    if (FLOW_STEPS.includes(step)) lastFlowStep = step;

    screens.forEach((screen) => {
      screen.classList.toggle('is-active', screen.dataset.step === step);
    });

    if (FLOW_STEPS.includes(step)) updateProgress(step);
    syncAmountDisplay();
  }

  function syncAmountDisplay() {
    const formatted = formatCurrency(selectedAmount);
    if (amountInput) amountInput.value = formatted;
    if (confirmAmountEl) confirmAmountEl.textContent = 'R$ ' + formatted;
    if (successAmountEl) successAmountEl.textContent = 'R$ ' + formatted;

    chips.forEach((chip) => {
      chip.classList.toggle('is-selected', Number(chip.dataset.amount) === selectedAmount);
    });
  }

  function parseAmount(raw) {
    const digits = raw.replace(/\D/g, '');
    const cents = parseInt(digits || '0', 10);
    return Math.max(50, cents / 100);
  }

  function bindNavigation() {
    document.querySelectorAll('[data-goto]').forEach((el) => {
      el.addEventListener('click', (e) => {
        e.preventDefault();
        showScreen(el.dataset.goto);
      });
    });

    document.querySelectorAll('[data-dismiss]').forEach((el) => {
      el.addEventListener('click', (e) => {
        e.preventDefault();
        showScreen('home-deferred');
      });
    });

    document.querySelectorAll('[data-back]').forEach((el) => {
      el.addEventListener('click', (e) => {
        e.preventDefault();
        const backMap = {
          education: 'welcome',
          amount: 'education',
          confirm: 'amount',
        };
        showScreen(backMap[currentStep] || 'welcome');
      });
    });
  }

  function bindAmount() {
    if (!amountInput) return;

    amountInput.addEventListener('input', () => {
      selectedAmount = parseAmount(amountInput.value);
      syncAmountDisplay();
    });

    amountInput.addEventListener('blur', () => {
      if (selectedAmount < 50) selectedAmount = 50;
      syncAmountDisplay();
    });

    chips.forEach((chip) => {
      chip.addEventListener('click', () => {
        selectedAmount = Number(chip.dataset.amount);
        syncAmountDisplay();
      });
    });
  }

  bindNavigation();
  bindAmount();
  showScreen('home');
})();
