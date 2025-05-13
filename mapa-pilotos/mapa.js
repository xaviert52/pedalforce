/* ----------------------------------------------------------
   mapa.js  —  Leaflet + parser KML propio (gx:Track friendly)
   1. Carga live_093944.kml.
   2. Para cada <Placemark> extrae:
         - su <name>
         - si existe <Point><coordinates> ➜ usa ese punto
         - si existe <LineString>/<gx:Track> ➜ usa LA ÚLTIMA coord
   3. Dibuja un marcador con nombre + lat/lon.
----------------------------------------------------------- */

function log(msg, extra = {}) { console.log('[MAP]', msg, extra); }
function logErr(msg, extra = {}) { console.error('[MAP‑ERR]', msg, extra); }

/* ---------- Mapa ---------- */
const map = L.map('map').setView([0, 0], 2);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom: 19,
  attribution: '© OpenStreetMap contributors'
}).addTo(map);

/* ---------- Cargar KML ---------- */
fetch('live_093944.kml')
  .then(r => r.text())
  .then(kmlTxt => {
    const dom = new DOMParser().parseFromString(kmlTxt, 'text/xml');

    const KML_NS  = 'http://www.opengis.net/kml/2.2';
    const GX_NS   = 'http://www.google.com/kml/ext/2.2';

    const ns = { kml: KML_NS, gx: GX_NS };
    const placemarks = dom.getElementsByTagNameNS(KML_NS, 'Placemark');

    const markers = [];

    [...placemarks].forEach(pm => {
      /* ---- nombre ---- */
      const nameTag = pm.getElementsByTagNameNS(KML_NS, 'name')[0];
      const nombre  = nameTag ? nameTag.textContent.trim() : 'Sin nombre';

      /* ---- intentar Point ---- */
      let coordText = null;

      const pointTag = pm.getElementsByTagNameNS(KML_NS, 'Point')[0];
      if (pointTag) {
        const c = pointTag.getElementsByTagNameNS(KML_NS, 'coordinates')[0];
        if (c) coordText = c.textContent.trim();
      }

      /* ---- si no hay Point, buscar LineString ---- */
      if (!coordText) {
        const ls = pm.getElementsByTagNameNS(KML_NS, 'LineString')[0];
        if (ls) {
          const c = ls.getElementsByTagNameNS(KML_NS, 'coordinates')[0];
          if (c) {
            const coords = c.textContent.trim().split(/\s+/);
            coordText = coords[coords.length - 1];              // última
          }
        }
      }

      /* ---- si tampoco hay LineString, buscar gx:Track ---- */
      if (!coordText) {
        const track = pm.getElementsByTagNameNS(GX_NS, 'Track')[0];
        if (track) {
          const gxCoords = track.getElementsByTagNameNS(GX_NS, 'coord');
          if (gxCoords.length) {
            coordText = gxCoords[gxCoords.length - 1].textContent.trim();
          }
        }
      }

      if (!coordText) {
        log('Placemark sin coordenadas válidas', nombre);
        return;
      }

      /* ---- crear marcador ---- */
      const [lon, lat] = coordText.split(',').map(Number);
      if (isNaN(lat) || isNaN(lon)) {
        log('Coordenada ilegal', { nombre, coordText });
        return;
      }

      const marker = L.marker([lat, lon])
        .bindPopup(`<strong>${nombre}</strong><br>${lat.toFixed(6)}, ${lon.toFixed(6)}`)
        .addTo(map);

      markers.push(marker);
    });

    /* ---- ajustar vista ---- */
    if (markers.length) {
      const group = L.featureGroup(markers);
      map.fitBounds(group.getBounds());
      log(`Marcadores mostrados: ${markers.length}`);
    } else {
      logErr('No se encontró ninguna coordenada en el KML');
    }
  })
  .catch(e => logErr('Error cargando KML', e));
