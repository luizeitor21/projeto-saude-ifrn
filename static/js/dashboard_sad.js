document.addEventListener('DOMContentLoaded', function () {
    const elDadosAgendamentos = document.getElementById('dados-agendamentos');
    const elDadosDisponiveis = document.getElementById('dados-disponiveis');

    const canvasAgendamentos = document.getElementById('graficoAgendamentosDia');
    const canvasDisponiveis = document.getElementById('graficoHorariosDisponiveis');

    if (elDadosAgendamentos && canvasAgendamentos) {
        const dadosAg = JSON.parse(elDadosAgendamentos.textContent);

        new Chart(canvasAgendamentos, {
            type: 'bar',
            data: {
                labels: dadosAg.labels.length ? dadosAg.labels : ['Sem registros'],
                datasets: [{
                    label: 'Agendamentos Ativos',
                    data: dadosAg.valores.length ? dadosAg.valores : [0],
                    backgroundColor: '#cd191e',
                    borderColor: '#a31216',
                    borderWidth: 1,
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: { stepSize: 1, precision: 0 }
                    }
                }
            }
        });
    }

    if (elDadosDisponiveis && canvasDisponiveis) {
        const dadosDisp = JSON.parse(elDadosDisponiveis.textContent);

        new Chart(canvasDisponiveis, {
            type: 'bar',
            data: {
                labels: dadosDisp.labels,
                datasets: [{
                    label: 'Horários Disponíveis',
                    data: dadosDisp.valores,
                    backgroundColor: '#2f9e41',
                    borderColor: '#1e6b2b',
                    borderWidth: 1,
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: { stepSize: 1, precision: 0 }
                    }
                }
            }
        });
    }
});