document.addEventListener('DOMContentLoaded', function () {
    const elementoDados = document.getElementById('dados-campi');
    const containerMapa = document.getElementById('mapa-campi');

    if (!elementoDados || !containerMapa) {
        return;
    }

    const campi = JSON.parse(elementoDados.textContent);

    // Centraliza inicialmente no estado do Rio Grande do Norte
    const mapa = L.map('mapa-campi').setView([-5.7945, -36.5260], 8);

    // Camada base gratuita do OpenStreetMap
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(mapa);

    const marcadoresPorId = {};
    const coordenadas = [];

    campi.forEach(function (campus) {
        const lat = Number(campus.latitude);
        const lng = Number(campus.longitude);

        if (Number.isNaN(lat) || Number.isNaN(lng)) {
            return;
        }

        const popupHtml = `
            <div style="min-width: 210px;">
                <strong style="color: #1e6b2b; font-size: 14px;">${campus.nome}</strong><br>
                <span class="text-muted">${campus.cidade} — RN</span><br>
                <small>${campus.endereco}</small>
                <hr style="margin: 6px 0;">
                <small>
                    <strong>Funcionários de Saúde:</strong> ${campus.total_funcionarios}<br>
                    <strong>Usuários Cadastrados:</strong> ${campus.total_usuarios}<br>
                    <strong>Coordenadas:</strong> ${lat.toFixed(4)}, ${lng.toFixed(4)}
                </small>
            </div>
        `;

        const marcador = L.marker([lat, lng]).addTo(mapa).bindPopup(popupHtml);
        marcadoresPorId[campus.id] = marcador;
        coordenadas.push([lat, lng]);
    });

    // Ajusta automaticamente o enquadramento do mapa conforme os campi cadastrados
    if (coordenadas.length === 1) {
        mapa.setView(coordenadas[0], 14);
    } else if (coordenadas.length > 1) {
        mapa.fitBounds(coordenadas, { padding: [40, 40] });
    }

    // Botões "Ver no mapa" da tabela de campi
    document.querySelectorAll('.btn-focar-campus').forEach(function (botao) {
        botao.addEventListener('click', function () {
            const campusId = botao.getAttribute('data-campus-id');
            const marcador = marcadoresPorId[campusId];

            if (marcador) {
                const pos = marcador.getLatLng();
                mapa.flyTo(pos, 15, { duration: 0.8 });
                marcador.openPopup();
                containerMapa.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
        });
    });

    // Preenche automaticamente latitude e longitude ao clicar em qualquer ponto do mapa
    mapa.on('click', function (evento) {
        const campoLat = document.getElementById('id_latitude');
        const campoLng = document.getElementById('id_longitude');

        if (campoLat && campoLng) {
            campoLat.value = evento.latlng.lat.toFixed(6);
            campoLng.value = evento.latlng.lng.toFixed(6);
        }
    });
});