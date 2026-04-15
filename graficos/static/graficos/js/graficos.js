/**
 * graficos.js — Inicialização dos gráficos Chart.js
 * Espera a variável global CHART_DATA definida no template.
 */

// ── Defaults globais ────────────────────────────────────────────────────────
Chart.defaults.font.family = "'Inter', sans-serif";
Chart.defaults.font.size = 12;
Chart.defaults.color = '#6b7280';
Chart.defaults.plugins.legend.labels.usePointStyle = true;
Chart.defaults.plugins.legend.labels.padding = 16;
Chart.defaults.plugins.legend.labels.font = { size: 12 };
Chart.defaults.plugins.tooltip.backgroundColor = '#1e293b';
Chart.defaults.plugins.tooltip.titleColor = '#f1f5f9';
Chart.defaults.plugins.tooltip.bodyColor = '#cbd5e1';
Chart.defaults.plugins.tooltip.padding = 12;
Chart.defaults.plugins.tooltip.cornerRadius = 10;
Chart.defaults.plugins.tooltip.displayColors = true;
Chart.defaults.plugins.tooltip.boxPadding = 4;


// ── Função principal ────────────────────────────────────────────────────────
function initCharts(data) {
    initReceitaMensalChart(data);
    initCategoriasChart(data);
    initDistribuicaoChart(data);
    initProdutosChart(data);
    initPedidosChart(data);
}


// ── 1. Receita Mensal — área com gradiente ──────────────────────────────────
function initReceitaMensalChart(data) {
    const canvas = document.getElementById('receitaMensalChart');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    const gradient = ctx.createLinearGradient(0, 0, 0, 260);
    gradient.addColorStop(0, 'rgba(99, 102, 241, 0.25)');
    gradient.addColorStop(0.7, 'rgba(99, 102, 241, 0.05)');
    gradient.addColorStop(1, 'rgba(99, 102, 241, 0)');

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.labelsMeses,
            datasets: [{
                label: 'Receita',
                data: data.dadosReceita,
                borderColor: '#6366f1',
                backgroundColor: gradient,
                borderWidth: 2.5,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#6366f1',
                pointBorderWidth: 2,
                pointRadius: 4,
                pointHoverRadius: 7,
                pointHoverBackgroundColor: '#6366f1',
                fill: true,
                tension: 0.4,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: { mode: 'index', intersect: false },
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: (ctx) =>
                            ' R$ ' + ctx.raw.toLocaleString('pt-BR', { minimumFractionDigits: 2 }),
                    },
                },
            },
            scales: {
                x: {
                    grid: { display: false },
                    border: { display: false },
                    ticks: { color: '#9ca3af' },
                },
                y: {
                    grid: { color: '#f3f4f6', drawBorder: false },
                    border: { display: false, dash: [4, 4] },
                    ticks: {
                        color: '#9ca3af',
                        callback: (v) => 'R$ ' + (v / 1000).toFixed(0) + 'k',
                    },
                },
            },
        },
    });
}


// ── 2. Vendas por Categoria — barras verticais ──────────────────────────────
function initCategoriasChart(data) {
    const canvas = document.getElementById('categoriasChart');
    if (!canvas) return;

    new Chart(canvas.getContext('2d'), {
        type: 'bar',
        data: {
            labels: data.labelsCategorias,
            datasets: [{
                label: 'Receita Total',
                data: data.dadosCategorias,
                backgroundColor: data.coresCategorias.map((c) => c + 'cc'),
                borderColor: data.coresCategorias,
                borderWidth: 1.5,
                borderRadius: 8,
                borderSkipped: false,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: { mode: 'index', intersect: false },
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: (ctx) =>
                            ' R$ ' + ctx.raw.toLocaleString('pt-BR', { minimumFractionDigits: 2 }),
                    },
                },
            },
            scales: {
                x: {
                    grid: { display: false },
                    border: { display: false },
                    ticks: { color: '#9ca3af', maxRotation: 30 },
                },
                y: {
                    grid: { color: '#f3f4f6' },
                    border: { display: false },
                    ticks: {
                        color: '#9ca3af',
                        callback: (v) => 'R$ ' + (v / 1000).toFixed(0) + 'k',
                    },
                },
            },
        },
    });
}


// ── 3. Distribuição de Receita — doughnut ───────────────────────────────────
function initDistribuicaoChart(data) {
    const canvas = document.getElementById('distribuicaoChart');
    if (!canvas) return;

    new Chart(canvas.getContext('2d'), {
        type: 'doughnut',
        data: {
            labels: data.labelsCategorias,
            datasets: [{
                data: data.dadosCategorias,
                backgroundColor: data.coresCategorias.map((c) => c + 'dd'),
                borderColor: '#ffffff',
                borderWidth: 3,
                hoverOffset: 8,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '65%',
            plugins: {
                legend: {
                    display: true,
                    position: 'bottom',
                    labels: { font: { size: 10 }, padding: 10 },
                },
                tooltip: {
                    callbacks: {
                        label: (ctx) => {
                            const total = ctx.dataset.data.reduce((a, b) => a + b, 0);
                            const pct = ((ctx.raw / total) * 100).toFixed(1);
                            return ` ${pct}% — R$ ${ctx.raw.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`;
                        },
                    },
                },
            },
        },
    });
}


// ── 4. Top Produtos — barras horizontais ────────────────────────────────────
function initProdutosChart(data) {
    const canvas = document.getElementById('produtosChart');
    if (!canvas) return;

    // Encurtar labels longos
    const shortLabels = data.labelsProdutos.map((l) =>
        l.length > 28 ? l.slice(0, 26) + '…' : l
    );

    new Chart(canvas.getContext('2d'), {
        type: 'bar',
        data: {
            labels: shortLabels,
            datasets: [{
                label: 'Receita Total',
                data: data.dadosProdutos,
                backgroundColor: data.coresProdutos.map((c) => c + 'bb'),
                borderColor: data.coresProdutos,
                borderWidth: 1.5,
                borderRadius: 6,
                borderSkipped: false,
            }],
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: (ctx) =>
                            ' R$ ' + ctx.raw.toLocaleString('pt-BR', { minimumFractionDigits: 2 }),
                    },
                },
            },
            scales: {
                x: {
                    grid: { color: '#f3f4f6' },
                    border: { display: false },
                    ticks: {
                        color: '#9ca3af',
                        callback: (v) => 'R$ ' + (v / 1000).toFixed(0) + 'k',
                    },
                },
                y: {
                    grid: { display: false },
                    border: { display: false },
                    ticks: { color: '#374151', font: { size: 11 } },
                },
            },
        },
    });
}


// ── 5. Volume de Pedidos Mensais — linha ────────────────────────────────────
function initPedidosChart(data) {
    const canvas = document.getElementById('pedidosChart');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    const gradient = ctx.createLinearGradient(0, 0, 0, 290);
    gradient.addColorStop(0, 'rgba(16, 185, 129, 0.20)');
    gradient.addColorStop(1, 'rgba(16, 185, 129, 0)');

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.labelsMeses,
            datasets: [{
                label: 'Pedidos',
                data: data.dadosPedidos,
                borderColor: '#10b981',
                backgroundColor: gradient,
                borderWidth: 2.5,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#10b981',
                pointBorderWidth: 2,
                pointRadius: 4,
                pointHoverRadius: 7,
                pointHoverBackgroundColor: '#10b981',
                fill: true,
                tension: 0.4,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: { mode: 'index', intersect: false },
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: (ctx) => ' ' + ctx.raw.toLocaleString('pt-BR') + ' pedidos',
                    },
                },
            },
            scales: {
                x: {
                    grid: { display: false },
                    border: { display: false },
                    ticks: { color: '#9ca3af' },
                },
                y: {
                    grid: { color: '#f3f4f6' },
                    border: { display: false },
                    ticks: { color: '#9ca3af' },
                },
            },
        },
    });
}
