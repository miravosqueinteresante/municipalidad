---
layout: page
title: "Podar árboles fue el reclamo más frecuente de Asunción y llegó el temporal del 8 de diciembre"
permalink: /emergencia-2026/
description: "Entre 2023 y septiembre de 2026 la ciudad registró pedidos de poda y destronque. La dependencia que los recibe cierra una fracción mínima. El registro no permite vincular un pedido con una caída."
last_modified_at: 2026-12-16
---

{% assign a = site.data.arbolado %}
{% assign e = site.data.emergencia %}
{% assign r = site.data.reclamos %}
{% assign s = e.espera.servicio %}
{% assign ga = e.cierre | where: "etiqueta", "Gestión Ambiental" | first %}
{% assign cobertura = e.cobertura_finalizados["2024"] %}
{% assign admin_data = site.data.administraciones %}
{% assign pasos = site.data.emergencia_cronologia.hitos | where: "paso", true %}

<div class="emergencia-hero">
  {% include emergencia-arbol.svg %}
  <div class="kpi-grid">
    <div class="kpi-card">
      <div class="kpi-value">{{ a.grupos[0].total | numero }}</div>
      <div class="kpi-label">Pedidos de poda y destronque</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ a.titular.total | numero }}</div>
      <div class="kpi-label">Poda en vía pública, categoría más frecuente</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ a.grupos[0].total | times: 100.0 | divided_by: r.kpis.total | round: 1 | replace: ".", "," }}%</div>
      <div class="kpi-label">Del total de reclamos registrados, por poda y destronque</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ a.total_registros_arbolado | numero }}</div>
      <div class="kpi-label">Registros en diez categorías de arbolado</div>
    </div>
  </div>
</div>

<p class="dash-note">
  Corte del registro: {{ e._meta.fecha_corte }}. Fuente: Departamento de Atención al Ciudadano,
  pedido {{ a._meta.pedido }}, Memo D.A.C. N.º 34/2026. «Pedidos» son trámites registrados, no árboles
  distintos.
</p>

<section class="home-section">
  <h2 class="section-title">Cómo llegamos acá</h2>
  <ol class="pasos">
    {% for h in pasos %}
    <li class="paso">
      <span class="paso-fecha">{{ h.fecha | date: "%d/%m/%Y" }}</span>
      <span class="paso-texto">{{ h.hecho }}</span>
    </li>
    {% endfor %}
  </ol>
</section>

<section class="home-section">
  <h2 class="section-title">Quién gobernaba</h2>

  <p>
    El período de esta página abarca tres gobiernos municipales y una intervención. El registro de
    reclamos, en cambio, contiene solo registros de las gestiones Rodríguez y Bello: la gestión actual no
    tiene ningún día en él. Cada cifra del dataset pertenece a una de esas administraciones y a una fecha.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th scope="col">Período</th>
          <th scope="col">Cargo</th>
          <th scope="col">Partido / origen</th>
        </tr>
      </thead>
      <tbody>
        {% for adm in admin_data.administraciones %}
        <tr>
          <td>
            {% if adm.desde_texto %}{{ adm.desde_texto }}{% else %}{{ adm.desde | date: "%d/%m/%Y" }}{% endif %} –
            {% if adm.hasta_texto %}{{ adm.hasta_texto }}{% elsif adm.hasta %}{{ adm.hasta | date: "%d/%m/%Y" }}{% else %}en curso{% endif %}
          </td>
          <td><strong>{{ adm.intendente }}</strong><br>{{ adm.cargo }}</td>
          <td>{{ adm.partido }}</td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>

  <div class="note">
    <strong>El límite que ordena todo lo demás.</strong>
    El registro corta el {{ e._meta.fecha_corte }}. Soledad Núñez asumió el 3/11/2026, 53 días después:
    <strong>el dataset no contiene ningún día de su gestión</strong>. Ninguna cifra del registro puede
    atribuírsele. La respuesta a la emergencia, en cambio, ocurrió bajo su administración, con 35 días en
    el cargo.
  </div>
</section>

<section class="home-section">
  <h2 class="section-title">Qué muestra el registro</h2>

  <p>
    La mayoría de los pedidos de arbolado los recibe Gestión Ambiental. Estas son las tasas de cierre de
    toda la dependencia por año, no solo de las categorías de arbolado: es lo que figura como finalizado
    sobre el total de cada año.
  </p>

  <div class="kpi-grid">
    <div class="kpi-card">
      <div class="kpi-value">{{ ga.por_anio["2023"].tasa | replace: ".", "," }}%</div>
      <div class="kpi-label">2023</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value"><span class="sin-datos">sin datos</span></div>
      <div class="kpi-label">2024</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ ga.por_anio["2025"].tasa | replace: ".", "," }}%</div>
      <div class="kpi-label">2025</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ ga.por_anio["2026"].tasa | replace: ".", "," }}%</div>
      <div class="kpi-label">2026*</div>
    </div>
  </div>

  <p>
    De los {{ s.n | numero }} pedidos de poda y destronque que siguen abiertos, el
    {{ s.cubos.gte730 | times: 100.0 | divided_by: s.n | round: 1 | replace: ".", "," }} % lleva más de
    dos años esperando. La mediana es de {{ s.mediana | round: 0 | numero }} días. Se mide desde la fecha
    que consta en el archivo, no desde la presentación del vecino.
  </p>

  <p class="dash-note">
    En 2024 el listado de finalizados cubre {{ cobertura.cubiertas }} de {{ cobertura.totales }}
    dependencias y Gestión Ambiental no está entre ellas: los
    {{ ga.por_anio["2024"].pendientes | numero }} pedidos de ese año no tienen una sola fila finalizada.
    Puede que no haya cerrado nada o que el listado esté incompleto; por eso dice «sin datos» y no «0 %».
    * 2026 llega hasta el {{ e._meta.fecha_corte }}: es un año incompleto.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">Lo que dijo la Municipalidad</h2>

  <p>
    El 5 de marzo de 2026, la Municipalidad de Asunción publicó una nota sobre la caída de árboles tras
    una tormenta. Sobre el director de Servicios Urbanos, Ing. Armando Becvort, el texto consigna:
  </p>

  <blockquote>
    <p>
      «Asimismo, admitió que la cantidad de solicitudes de poda y corte supera actualmente la capacidad
      operativa del Municipio, dada la magnitud del arbolado urbano existente».
    </p>
    <p><small>Texto de la nota municipal del 5/3/2026, gestión Bello.</small></p>
  </blockquote>

  <p>
    La misma nota estima «preliminarmente» que más de 70 árboles requerirán intervención progresiva. Es
    una estimación, no un inventario. El registro no dice qué se hizo con esos ejemplares.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">Lo que el registro no permite afirmar</h2>

  <div class="limites">
    <div class="limite">
      <h3>No identifica árboles</h3>
      <p>
        Cada fila es un trámite: número, fecha, tipo y dependencia. No tiene coordenadas, especie ni
        identificador de ejemplar. Permite contar trámites; no permite saber cuántos árboles distintos
        había detrás.
      </p>
    </div>
    <div class="limite">
      <h3>No vincula un reclamo con una caída</h3>
      <p>
        El temporal es del 8/12/2026 y el registro corta el {{ e._meta.fecha_corte }}. No hay ningún campo
        que conecte un pedido previo con un árbol caído. Ni esa relación ni su ausencia se pueden probar
        con este archivo.
      </p>
    </div>
    <div class="limite">
      <h3>No prueba ejecución</h3>
      <p>
        «Finalizado» es una clasificación administrativa. Los campos de texto libre del archivo incluyen
        finalizaciones como «no se constató lo denunciado». Un registro cerrado no equivale a una poda
        hecha.
      </p>
    </div>
  </div>
</section>

<section class="home-section">
  <h2 class="section-title">Cuidar el árbol, no solo el reclamo</h2>

  <p>
    La ciudad ya tiene el plan escrito. La Ordenanza 340/13, vigente desde 2013, obliga a llevar un
    registro de árboles, a protegerlos en las obras y a dejarles tierra en la vereda. Lo que no se
    conoce es la evidencia de que se cumpla: ninguno de esos controles forma parte de la información
    pública que este trabajo pudo consultar.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th scope="col">Lo que la ordenanza ya exige</th>
          <th scope="col">Artículo</th>
          <th scope="col">Qué permitiría verificar</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Un registro actualizado de los árboles, con ubicación, especie y edad aproximada.</td>
          <td>15</td>
          <td>Cuántos árboles hay, de qué especie y dónde.</td>
        </tr>
        <tr>
          <td>En las aceras, un cantero de hasta 1,00 × 1,00 m con los bordes protegidos por un cordón.</td>
          <td>17</td>
          <td>Cuántos árboles están en tierra y no rodeados de cemento.</td>
        </tr>
        <tr>
          <td>Las obras no son causa de tala; los planos deben proyectarse para evitarla.</td>
          <td>9 y 10</td>
          <td>Cuántas talas se autorizaron por obra y cuántas se evitaron.</td>
        </tr>
        <tr>
          <td>Tala o trasplante de particulares con certificado de un profesional idóneo.</td>
          <td>12</td>
          <td>Si la autorización se apoyó en un criterio técnico.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3>La demanda, por tipo de intervención</h3>

  <p>
    De los {{ a.grupos[0].total | numero }} pedidos del núcleo, {{ a.grupos[0].categorias[0].total | numero }}
    son de poda y {{ a.grupos[0].categorias[1].total | numero }} de destronque: el
    {{ a.grupos[0].categorias[1].total | times: 100.0 | divided_by: a.grupos[0].total | round: 0 }} % de lo
    que se pide es sacar el árbol, no podarlo. Una ciudad donde uno de cada tres pedidos es de
    extracción necesita una meta de copa, no una cola de espera.
  </p>

  <h3>Un caso en la misma sesión</h3>

  <p>
    Según HOY (publicado el 11/12/2026), en la sesión convocada por la emergencia la Junta Municipal
    aprobó por 16 votos contra 6 dos excepciones al Plan Regulador, entre ellas un edificio de 44 pisos
    en Ntra. Señora del Carmen y Dr. López Moreira
    (<a href="https://www.hoy.com.py/politica/2026/12/11/en-plena-emergencia-concejales-aprueban-construccion-de-edificio-de-44-pisos" target="_blank" rel="noopener noreferrer">HOY, 11/12/2026</a>).
    El mismo diario menciona un reporte de 1.500 árboles caídos, con un récord anterior de 800; La
    Política Online informó más de 1.600 el 10/12/2026. No hay un conteo oficial único.
  </p>

  <p>
    La ordenanza exige que los planos de obra eviten la tala (art. 9) y que los predios de más de
    1.000 m² presenten un proyecto de arborización (art. 14). Los dictámenes del Consejo del Plan
    Regulador no forman parte del registro disponible para este trabajo: no se puede verificar si esas
    exigencias se evaluaron. Esa es, exactamente, la pregunta que la ciudad no puede responder hoy.
  </p>

  <p class="dash-note">
    El registro mide volumen y espera; no mide calidad de poda, estado de las raíces ni superficie
    impermeable. Por eso esta sección propone indicadores y no dictamina sobre el pasado.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">Qué preguntar y qué proponer</h2>

  <p>
    El registro termina el {{ e._meta.fecha_corte }}. A las gestiones que aparecen en estos datos se les
    puede pedir cuentas por lo que registraron. A la gestión actual, no: no tiene un solo día en el
    archivo. Por eso a la primera se le pregunta y a la segunda se le propone. Ninguna de las preguntas
    se responde con este registro, y cualquiera puede presentarlas por escrito como pedido de acceso a la
    información pública (Ley 5282/2014).
  </p>

  <h3>Al registro de las gestiones anteriores</h3>

  <ol class="preguntas">
    <li>¿Cuántos de los {{ a.grupos[0].total | numero }} pedidos de poda y destronque fueron ejecutados, y en qué fecha?</li>
    <li>¿Por qué el listado de finalizados de 2024 no incluye a Gestión Ambiental, que recibió {{ ga.por_anio["2024"].pendientes | numero }} pedidos?</li>
    <li>¿Existe una orden de trabajo por cada reclamo? ¿Se puede publicar, aunque sea agregada por barrio y mes?</li>
    <li>¿Qué pasó con los más de 70 árboles que la propia Municipalidad estimó que requerían intervención en marzo de 2026?</li>
    <li>La Ley 4928/2013 fija cinco días hábiles, contados desde el acta de inspección, para que la Municipalidad resuelva si autoriza o rechaza una poda o una tala. ¿Se cumplió ese plazo en las {{ a.grupos[1].total | numero }} solicitudes de autorización?</li>
  </ol>

  <h3>A la gestión actual: qué permitiría planificar</h3>

  <p>
    Cuatro propuestas que salen de lo que este registro no puede medir.
  </p>

  <ol class="preguntas">
    <li>
      <strong>Una fecha de cierre por trámite.</strong> Con eso «finalizado» deja de ser una etiqueta y
      pasa a ser un dato verificable, y el atraso se puede medir mes a mes.
    </li>
    <li>
      <strong>Una línea de base y una meta pública.</strong> Hoy hay {{ s.n | numero }} pedidos abiertos
      y el {{ s.cubos.gte730 | times: 100.0 | divided_by: s.n | round: 1 | replace: ".", "," }} % supera
      los dos años. Sin línea de base no hay forma de saber si la situación mejora.
    </li>
    <li>
      <strong>Priorizar por antigüedad y por zona, no por orden de llegada.</strong> El registro permite
      ordenar la cola por fecha y agruparla por barrio: en 2025 los pedidos de arbolado aparecen en
      {{ e.barrios["2025"].con_arbolado }} de los {{ e.barrios["2025"].total }} barrios que registran
      reclamos. La ruta se puede planificar en lugar de improvisarse.
    </li>
    <li>
      <strong>Publicar el inventario de riesgo y la coordinación con ANDE.</strong> La nota municipal de
      marzo de 2026 dice que identificar árboles con riesgo de caída es técnicamente posible. Publicar ese
      listado y el estado del trabajo con ANDE sobre el tendido convierte una intención en un plan
      verificable.
    </li>
  </ol>
</section>

<section class="home-section">
  <h2 class="section-title">El archivo completo</h2>

  <details>
    <summary>Las diez categorías de arbolado, año por año</summary>
    <div class="table-wrap">
      <table class="dash-table">
        <thead>
          <tr>
            <th scope="col">Categoría</th>
            <th scope="col">Total</th>
            <th scope="col">2023</th>
            <th scope="col">2024</th>
            <th scope="col">2025</th>
            <th scope="col">2026*</th>
          </tr>
        </thead>
        <tbody>
          {% for grupo in a.grupos %}
            {% for c in grupo.categorias %}
            <tr>
              <td>{{ c.etiqueta }}</td>
              <td><strong>{{ c.total | numero }}</strong></td>
              <td>{{ c.por_anio["2023"] | numero }}</td>
              <td>{{ c.por_anio["2024"] | numero }}</td>
              <td>{{ c.por_anio["2025"] | numero }}</td>
              <td>{{ c.por_anio["2026"] | numero }}</td>
            </tr>
            {% endfor %}
          {% endfor %}
        </tbody>
      </table>
    </div>
    <p class="dash-note">
      * Hasta el {{ e._meta.fecha_corte }}. La suma de las columnas anuales coincide con cada total.
      <a href="{{ '/emergencia-2026/taxonomia/' | relative_url }}">Ver la taxonomía y sus límites</a>.
    </p>
  </details>

  <details>
    <summary>La cronología institucional completa</summary>
    <div class="table-wrap">
      <table class="dash-table">
        <thead>
          <tr>
            <th scope="col">Fecha</th>
            <th scope="col">Hecho</th>
            <th scope="col">Fuente</th>
          </tr>
        </thead>
        <tbody>
          {% assign hitos = site.data.emergencia_cronologia.hitos | where: "publicar", true %}
          {% for h in hitos %}
          <tr>
            <td>{{ h.fecha | date: "%d/%m/%Y" }}</td>
            <td>{{ h.hecho }}{% if h.nota %}<br><small>{{ h.nota }}</small>{% endif %}</td>
            <td>
              {% if h.fuente_url %}<a href="{{ h.fuente_url }}" target="_blank" rel="noopener noreferrer">{{ h.fuente_titulo | split: " — " | first }}</a>{% else %}{{ h.fuente_titulo | split: " — " | first }}{% endif %}
            </td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </details>

  <details>
    <summary>Cómo se calculó y qué se corrigió</summary>
    <p>
      Las cifras del dataset no están escritas a mano: se generan con un script sobre los cuatro
      archivos Excel entregados por la Municipalidad. Las cifras que vienen de notas periodísticas se
      citan con su medio y su fecha. Un test independiente falla si una cifra del dataset deja de
      coincidir con los archivos.
    </p>
    <p>
      <strong>Correcciones.</strong> La primera versión de esta página publicaba una tasa de cierre de
      «4,3 %» para el núcleo de arbolado. Era incorrecta: el listado de finalizados de 2024 no incluye a la
      dependencia que gestiona el arbolado, así que ese año no es medible. La versión 2 reemplaza la tasa
      única por el desglose por dependencia y año, y muestra «sin datos» donde no hay medición.
      <a href="{{ '/emergencia-2026/v1/' | relative_url }}">Versión 1, publicada el 12/12/2026</a>.
    </p>
  </details>

  <ul>
    <li><a href="https://datospublicos.muchotexto.net/datos/reclamos.json" target="_blank" rel="noopener noreferrer">Dataset de reclamos (JSON)</a></li>
    <li><a href="https://datospublicos.muchotexto.net/datos/emergencia.json" target="_blank" rel="noopener noreferrer">Espera y cierre por dependencia (JSON)</a></li>
  </ul>
</section>

<div class="source-note" style="margin-top:2rem;">
  <p>
    <strong>Fuente:</strong> Departamento de Atención al Ciudadano, Municipalidad de Asunción, vía
    pedido de acceso a la información pública ID {{ a._meta.pedido }} (Ley 5282/2014), respondido
    mediante Memo D.A.C. N.º 34/2026. Datos anonimizados y agregados. Fecha de corte:
    {{ e._meta.fecha_corte }}.
  </p>
  <p>
    <strong>Proyecto independiente, no oficial.</strong> No pertenece a la Municipalidad de Asunción ni
    a ninguna fuerza política. Las citas se reproducen como declaraciones con fuente y fecha; este
    archivo no evalúa gestiones ni atribuye responsabilidad por la emergencia.
  </p>
</div>
