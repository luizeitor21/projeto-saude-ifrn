function inicializarMapaCampi() {
    const containerMapa =
        document.getElementById('mapa-campi') ||
        document.getElementById('mapaCampi') ||
        document.getElementById('mapa') ||
        document.getElementById('map');

    if (!containerMapa || containerMapa.dataset.inicializado === 'true') {
        return;
    }
    containerMapa.dataset.inicializado = 'true';

    // Coordenadas centrais do Rio Grande do Norte (RN)
    const centroRN = [-5.7945, -36.5500];
    const mapa = L.map(containerMapa.id).setView(centroRN, 7);

    // Camada visual Esri World Street Map (gratuita, HTTPS e sem exigência de API Key)
    L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri &mdash; Esri, DeLorme, NAVTEQ, TomTom, Intermap, iPC, NRCAN, Esri Japan, METI, Esri China (Hong Kong), Esri (Thailand)',
        maxZoom: 19
    }).addTo(mapa);

    // Carrega os dados dos campi enviados pelo Django via json_script
    const elementoDados =
        document.getElementById('dados-campi') ||
        document.getElementById('campi-data') ||
        document.querySelector('script[type="application/json"]');
    let listaCampi = [];

    if (elementoDados) {
        try {
            listaCampi = JSON.parse(elementoDados.textContent);
        } catch (erro) {
            console.error('Erro ao interpretar JSON dos campi:', erro);
        }
    }

    // Plota os marcadores de cada campus cadastrado
    const coordenadasPlotadas = [];

    listaCampi.forEach(function (campus) {
        const lat = parseFloat(campus.latitude);
        const lng = parseFloat(campus.longitude);

        if (!isNaN(lat) && !isNaN(lng)) {
            coordenadasPlotadas.push([lat, lng]);

            const totalFuncionarios = campus.total_funcionarios ?? 0;
            const totalUsuarios = campus.total_usuarios ?? 0;

            const conteudoPopup = `
                <div style="min-width: 200px;">
                    <strong style="color: #006633; font-size: 14px;">${campus.nome}</strong><br>
                    <span class="text-muted small">${campus.cidade || ''}</span>
                    <hr class="my-1">
                    <div class="small mb-1"><strong>Endereço:</strong> ${campus.endereco || 'Não informado'}</div>
                    <div class="small">
                        <span class="badge bg-success">${totalFuncionarios} profissional(is)</span>
                        <span class="badge bg-secondary">${totalUsuarios} usuário(s)</span>
                    </div>
                </div>
            `;

            L.marker([lat, lng])
                .addTo(mapa)
                .bindPopup(conteudoPopup);
        }
    });

    // Ajusta o zoom automaticamente para enquadrar todos os campi plotados
    if (coordenadasPlotadas.length > 0) {
        const limites = L.latLngBounds(coordenadasPlotadas);
        mapa.fitBounds(limites, { padding: [40, 40], maxZoom: 11 });
    }

    // Garante o redimensionamento correto dos blocos no Render
    setTimeout(function () {
        mapa.invalidateSize();
    }, 250);

    // Captura clique no mapa para preencher Latitude e Longitude no formulário
    const campoLatitude = document.getElementById('id_latitude');
    const campoLongitude = document.getElementById('id_longitude');
    let marcadorSelecao = null;

    mapa.on('click', function (evento) {
        const lat = evento.latlng.lat.toFixed(6);
        const lng = evento.latlng.lng.toFixed(6);

        if (campoLatitude) {
            campoLatitude.value = lat;
        }
        if (campoLongitude) {
            campoLongitude.value = lng;
        }

        if (marcadorSelecao) {
            marcadorSelecao.setLatLng(evento.latlng);
        } else {
            marcadorSelecao = L.marker(evento.latlng).addTo(mapa);
        }

        marcadorSelecao
            .bindPopup(`<strong>Novo ponto selecionado</strong><br>Lat: ${lat}<br>Lng: ${lng}`)
            .openPopup();
    });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', inicializarMapaCampi);
} else {
    inicializarMapaCampi();
}