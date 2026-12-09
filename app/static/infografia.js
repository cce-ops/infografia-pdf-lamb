/* infografia.js — lógica de la herramienta Infografía PDF */
(function () {
  function showMsg(texto, error) {
    var b = document.getElementById('banner');
    if (!b) return;
    b.textContent = texto;
    b.className = 'banner ' + (error ? 'error' : 'ok');
  }

  document.addEventListener('DOMContentLoaded', function () {
    var input = document.getElementById('file-input');
    if (input) {
      input.addEventListener('change', function () {
        var files = input.files || [];
        Array.prototype.forEach.call(files, function (f) {
          var cont = document.getElementById('lista-archivos');
          if (cont) {
            cont.innerHTML += '<div style="padding:6px;border-bottom:1px solid #e5e7eb;">📄 ' + f.name + ' (' + f.size + ' bytes)</div>';
          }
          showMsg('Archivo añadido: ' + f.name, false);
        });
      });
    }

    var btn = document.getElementById('btn-generar');
    if (btn) {
      btn.addEventListener('click', function () {
        var idioma = document.getElementById('idioma').value;
        var formato = document.getElementById('formato').value;
        var tema = document.getElementById('tema').value;
        var detalle = document.getElementById('detalle').value;
        btn.disabled = true;
        showMsg('Generando infografía con IA…', false);
        fetch('/api/analizar', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            texto: 'Documento subido',
            idioma: idioma,
            formato: formato,
            tema: tema,
            detalle: detalle
          })
        })
        .then(function (r) { return r.json(); })
        .then(function (data) {
          var res = document.getElementById('resultado-infografia');
          if (res) {
            res.innerHTML = '<div class="infocard"><h3>Infografía generada</h3><pre style="white-space:pre-wrap;font-size:12px">' + (data.texto || JSON.stringify(data)) + '</pre></div>';
          }
          showMsg('Infografía generada.', false);
        })
        .catch(function (e) { showMsg('Error: ' + e.message, true); })
        .finally(function () { btn.disabled = false; });
      });
    }

    var btnExp = document.getElementById('btn-exportar');
    if (btnExp) {
      btnExp.addEventListener('click', function () {
        showMsg('Exportación a PNG/HTML disponible próximamente.', false);
      });
    }
  });
})();
