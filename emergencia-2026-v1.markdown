---
layout: page
title: "Temporal del 8 de diciembre de 2026: el registro de reclamos y el arbolado urbano"
permalink: /emergencia-2026/v1/
sitemap: false
description: "Qué reclamaba la ciudadanía por el arbolado de Asunción, qué dijo la Municipalidad en marzo de 2026 y qué ocurrió en el temporal. Datos oficiales, con sus límites."
last_modified_at: 2026-12-12
---
<div class="note" style="margin-bottom:2rem;">
  <strong>Versión 1, publicada el 12 de diciembre de 2026.</strong> Esta es la versión original de la
  página, conservada para que las citas sigan teniendo destino. Contiene una tasa de cierre
  (4,3 %) que la <a href="{{ '/emergencia-2026/' | relative_url }}">versión 2</a> corrige: el listado
  de finalizados de 2024 no incluye a la dependencia que gestiona el arbolado, así que esa tasa no era
  medible. El resto de los datos no cambió.
</div>


{% assign a = site.data.arbolado %}
{% assign r = site.data.reclamos %}
{% assign admin_data = site.data.administraciones %}
{% assign servicio = a.grupos | where: "grupo", "servicio" | first %}
{% assign autorizaciones = a.grupos | where: "grupo", "autorizaciones" | first %}
{% assign otros = a.grupos | where: "grupo", "otros" | first %}
{% assign hitos = site.data.emergencia_cronologia.hitos | where: "publicar", true %}
{% assign cifras = site.data.emergencia_cronologia.cifras %}

{% assign rod = 0 %}
{% assign bel = 0 %}
{% assign con_estado = 0 %}
{% for c in servicio.categorias %}
  {% assign rod = rod | plus: c.por_administracion.rodriguez_2023_2025_08_21 | default: 0 %}
  {% assign bel = bel | plus: c.por_administracion.bello_2025_08_22_2026_09_11 | default: 0 %}
{% endfor %}
{% for grupo in a.grupos %}
  {% for c in grupo.categorias %}
    {% assign con_estado = con_estado | plus: c.por_estado.PENDIENTE | plus: c.por_estado.FINALIZADO %}
  {% endfor %}
{% endfor %}
{% assign otros_estados = a.total_registros_arbolado | minus: con_estado %}
{% assign servicio_finalizados = servicio.categorias[0].por_estado.FINALIZADO | plus: servicio.categorias[1].por_estado.FINALIZADO %}

<p class="page-description">
  Entre 2023 y el 11 de septiembre de 2026 la ciudadanía registró
  <strong>{{ servicio.total | numero }} pedidos de poda y destronque en la vía pública</strong> ante la
  Municipalidad de Asunción. En marzo de 2026 la gestión entonces a cargo declaró que esas solicitudes
  superaban su capacidad operativa. El 8 de diciembre de 2026 un temporal derribó árboles en la ciudad.
  Este archivo reconstruye esa secuencia con documentos oficiales, dice quién gobernaba en cada
  momento y explicita qué no permite afirmar el registro.
</p>

<div class="note">
  <strong>Tres fechas que no significan lo mismo.</strong>
  <strong>11/09/2026</strong> es el último día incluido en los {{ r.kpis.total | numero }} registros de reclamos
  que entregó la Municipalidad. <strong>8/12/2026</strong> es el temporal. <strong>12/12/2026</strong>
  es la fecha de esta página. Ninguna cifra de reclamos describe lo que ocurrió después de septiembre.
</div>

<section class="home-section">
  <h2 class="section-title">Los números del registro</h2>
  <div class="kpi-grid">
    <div class="kpi-card">
      <div class="kpi-value">{{ servicio.total | numero }}</div>
      <div class="kpi-label">Pedidos de poda y destronque</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ a.titular.total | numero }}</div>
      <div class="kpi-label">Poda en vía pública, categoría más frecuente</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ a.total_registros_arbolado | numero }}</div>
      <div class="kpi-label">Registros en diez categorías de arbolado</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-value">{{ servicio.total | times: 100.0 | divided_by: r.kpis.total | decimal: 1 }}%</div>
      <div class="kpi-label">Del total de reclamos registrados</div>
    </div>
  </div>
  <p class="dash-note">
    Corte del registro: {{ a._meta.fecha_corte }}. Fuente: Departamento de Atención al Ciudadano,
    pedido {{ a._meta.pedido }}, Memo D.A.C. N.º 34/2026. «Pedidos» son trámites registrados, no árboles
    distintos.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">1. Qué ocurrió</h2>

  <p>
    El temporal del martes 8 de diciembre de 2026 afectó a Asunción y al área metropolitana. La
    cobertura periodística de los días siguientes registró caída de árboles, cortes de energía y la
    crecida del río Paraguay. Las cifras que circularon no provienen de un balance oficial único y se
    publican acá con el medio que las informó y su fecha.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Indicador</th>
          <th>Valor informado</th>
          <th>Fuente y fecha</th>
          <th>Estado</th>
        </tr>
      </thead>
      <tbody>
        {% for c in cifras %}
        <tr>
          <td>{{ c.indicador }}</td>
          <td>{{ c.valor }}</td>
          <td>
            {% if c.fuente_url %}<a href="{{ c.fuente_url }}" target="_blank" rel="noopener noreferrer">{{ c.fuente_titulo }}</a>{% else %}{{ c.fuente_titulo }}{% endif %}{% if c.fuente_url_2 %}, <a href="{{ c.fuente_url_2 }}" target="_blank" rel="noopener noreferrer">{{ c.fuente_titulo_2 }}</a>{% endif %}, {% if c.fecha_texto %}{{ c.fecha_texto }}{% else %}{{ c.fecha | date: "%d/%m/%Y" }}{% endif %}{% if c.nota %}<br><small>{{ c.nota }}</small>{% endif %}
          </td>
          <td>
            {% case c.estado %}
              {% when "verified_primary" %}Verificado, fuente primaria
              {% when "verified_secondary" %}Verificado, prensa
              {% when "partially_verified" %}Parcial
              {% when "disputed" %}En disputa
              {% when "pending" %}Sin verificar
              {% else %}{{ c.estado }}
            {% endcase %}
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>

  <p>
    No hay un balance único: el conteo de fallecidos pasó de 8 el 9 de diciembre (DW) a 12 el 10 de
    diciembre (ABC Color y La Política Online), y no se identificó la institución que produjo ninguna de
    las dos cifras. Cuando dos medios informan valores distintos el mismo día, se publican ambos: no se
    promedian ni se elige el más alto.
  </p>

  <h3>Línea de tiempo</h3>
  <p>
    La secuencia incluye los hitos institucionales porque el período abarca tres gobiernos municipales
    y una intervención. Sin esas fechas, cualquier lectura de los datos atribuye registros al gobierno
    equivocado.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Fecha</th>
          <th>Hecho</th>
          <th>Fuente</th>
        </tr>
      </thead>
      <tbody>
        {% for h in hitos %}
        <tr>
          <td>{{ h.fecha | date: "%d/%m/%Y" }}</td>
          <td>
            {{ h.hecho }}
            {% if h.nota %}<br><small>{{ h.nota }}</small>{% endif %}
          </td>
          <td>
            {% if h.fuente_url %}<a href="{{ h.fuente_url }}" target="_blank" rel="noopener noreferrer">{{ h.fuente_titulo | split: " — " | first }}</a>{% else %}{{ h.fuente_titulo | split: " — " | first }}{% endif %}
            <br><small>{{ h.institucion }}{% if h.fecha_corte and h.fecha_corte != h.fecha %} · fuente del {{ h.fecha_corte | date: "%d/%m/%Y" }}{% endif %}</small>
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</section>

<section class="home-section">
  <h2 class="section-title">2. Quién gobernaba</h2>

  <p>
    El registro de reclamos cubre un período en el que la Municipalidad de Asunción tuvo dos
    intendentes colorados, una intervención dispuesta desde el Poder Ejecutivo y, al final, una
    intendenta opositora. Cada cifra de esta página corresponde a una de esas administraciones y a una
    fecha.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Período</th>
          <th>Cargo</th>
          <th>Partido / origen</th>
          <th>Nota</th>
        </tr>
      </thead>
      <tbody>
        {% for adm in admin_data.administraciones %}
        <tr>
          <td>
            {{ adm.desde | date: "%d/%m/%Y" }} –
            {% if adm.hasta %}{{ adm.hasta | date: "%d/%m/%Y" }}{% else %}en curso{% endif %}
          </td>
          <td>
            <strong>{{ adm.intendente }}</strong><br>{{ adm.cargo }}
          </td>
          <td>{{ adm.partido }}</td>
          <td>
            {{ adm.nota }}
            {% if adm.fuente %}<br><a href="{{ adm.fuente }}" target="_blank" rel="noopener noreferrer">Fuente</a>{% endif %}
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>

  <div class="note">
    <strong>El límite que ordena todo lo demás.</strong>
    El registro corta el <strong>11/09/2026</strong>. Soledad Núñez asumió el <strong>3/11/2026</strong>,
    53 días después. <strong>El dataset no contiene ningún día de su gestión</strong>: ninguna cifra de
    esta página puede atribuírsele. La respuesta a la emergencia, en cambio, ocurrió bajo su
    administración, con 35 días en el cargo, mayoría colorada en la Junta Municipal y un gobierno
    nacional de otro signo. Las dos cosas son ciertas al mismo tiempo y la página no elige entre ellas.
  </div>

  <h3>Composición de la Junta Municipal</h3>
  <p>
    {{ admin_data.junta_municipal.nota }}
    Presidencia: {{ admin_data.junta_municipal.presidencia }}.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">3. Lo que la ciudadanía reclamaba</h2>

  <p>
    El dataset no tiene una categoría «arbolado»: tiene diez que mencionan árboles, poda o destronque, y
    no son equivalentes. Una solicitud de servicio no es una autorización, una denuncia no es una
    evaluación técnica y un árbol caído no es un pedido de poda. Se publican separadas.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Grupo</th>
          <th>Qué mide</th>
          <th>Registros</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>{{ servicio.titulo }}</strong></td>
          <td>Solicitudes de intervención municipal sobre el arbolado de la vía pública.</td>
          <td>{{ servicio.total | numero }}</td>
        </tr>
        <tr>
          <td><strong>{{ autorizaciones.titulo }}</strong></td>
          <td>Permisos para que el particular pode o corte por su cuenta.</td>
          <td>{{ autorizaciones.total | numero }}</td>
        </tr>
        <tr>
          <td><strong>{{ otros.titulo }}</strong></td>
          <td>Poda interior, denuncias, evaluación fitosanitaria, retiro de ramas y árbol caído.</td>
          <td>{{ otros.total | numero }}</td>
        </tr>
        <tr>
          <td><strong>Total de las diez categorías</strong></td>
          <td>Contexto. No es «demanda de poda» y no se usa como titular.</td>
          <td>{{ a.total_registros_arbolado | numero }}</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3>Desglose por categoría y año</h3>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Categoría</th>
          <th>Total</th>
          <th>2023</th>
          <th>2024</th>
          <th>2025</th>
          <th>2026*</th>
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
    * 2026 llega solo hasta el 11/09/2026: no es un año completo y no se compara con los anteriores sin
    esa salvedad. La suma de las columnas anuales de cada categoría coincide con su total.
    {{ otros_estados }} registros de estas categorías están clasificados como anulados o de prueba y se
    conservan en el total.
  </p>

  <h3>Quién los recibió</h3>
  <p>
    De los {{ servicio.total | numero }} pedidos del núcleo de servicio, {{ rod | numero }} tienen fecha en la gestión
    Rodríguez y {{ bel | numero }} en la gestión Bello. La distribución por administración se calcula sobre la
    fecha del registro, no sobre la gestión que lo resolvió: un pedido ingresado en una administración
    puede haberse cerrado en otra.
  </p>
  <p>
    La Dirección General de Gestión Ambiental concentra {{ r.por_dependencia[0].total | numero }} registros sobre
    todas las categorías y la Dirección de la Policía Municipal de Vigilancia
    {{ r.por_dependencia[1].total | numero }}. Son totales generales, no de arbolado.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">4. Lo que la Municipalidad dijo</h2>

  <p>
    El 5 de marzo de 2026, la Municipalidad de Asunción publicó una nota sobre la caída de árboles tras
    una tormenta. Sobre el director de Servicios Urbanos, Ing. Armando Becvort, el texto consigna:
  </p>

  <blockquote>
    <p>
      «Asimismo, admitió que la cantidad de solicitudes de poda y corte supera actualmente la capacidad
      operativa del Municipio, dada la magnitud del arbolado urbano existente».
    </p>
    <p><small>Texto de la nota municipal del 5/3/2026.</small></p>
  </blockquote>

  <p>
    La misma nota informa que se realiza un relevamiento técnico en avenidas y que «preliminarmente, se
    estima que más de 70 árboles en distintos paseos y avenidas requerirán intervención progresiva». Son
    tres precisiones necesarias:
  </p>

  <ol>
    <li>
      <strong>«Más de 70» es una estimación preliminar</strong>, no un inventario cerrado ni una lista de
      ejemplares identificados.
    </li>
    <li>
      <strong>El «plan integral» está en el título de la nota, no en su cuerpo.</strong> El texto
      describe un relevamiento, una guía de arborización y un trabajo coordinado con ANDE, las Fuerzas
      Armadas y la Secretaría de Emergencia Nacional. Publicar «la Municipalidad anunció un plan
      integral» sin esa aclaración sobreafirma el documento.
    </li>
    <li>
      <strong>La declaración es de la gestión Bello (ANR)</strong>, la que administraba el arbolado
      cuando se acumuló la demanda que el registro muestra. No es «la Municipalidad» en abstracto: en
      este período hubo tres gobiernos y una intervención.
    </li>
  </ol>

  <p class="dash-note">
    El registro no dice qué intervenciones se ejecutaron sobre esos ejemplares ni cuántos siguieron
    pendientes. Esa información no está en el dataset y no se solicitó.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">5. El marco legal</h2>

  <p>
    La norma nacional es la <strong>Ley 4928/2013, de Protección al Arbolado Urbano</strong>, promulgada
    el 7 de junio de 2013 y publicada el 12 de junio de 2013, según el texto oficial de la Biblioteca y
    Archivo Central del Congreso Nacional. Un borrador anterior de este trabajo la citaba como
    «4928/14»: la fecha de promulgación que consta en el texto es 2013.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Norma</th>
          <th>Qué establece</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Ley 4928/2013, art. 5</td>
          <td>Prohíbe la tala sin autorización municipal; las podas quedan sujetas a los lineamientos de cada municipio.</td>
        </tr>
        <tr>
          <td>Ley 4928/2013, art. 6</td>
          <td>La poda severa, el trasplante y la tala, en terrenos públicos y privados, requieren autorización municipal.</td>
        </tr>
        <tr>
          <td>Ley 4928/2013, art. 7</td>
          <td>Las solicitudes se formulan por escrito, individualizando especie y motivos.</td>
        </tr>
        <tr>
          <td>Ley 4928/2013, art. 12</td>
          <td>Las podas se realizan en el período de reposo fisiológico y solo en los casos que la norma enumera.</td>
        </tr>
        <tr>
          <td>Ley 4928/2013, art. 20</td>
          <td>
            Plazo máximo de <strong>5 días hábiles</strong>, contados desde recibida el acta de
            inspección, para que la autoridad municipal se expida por resolución.
          </td>
        </tr>
        <tr>
          <td>Ordenanza 340/13</td>
          <td>
            Sancionada el 18/12/2013. Modifica la Ordenanza 60/98 y establece acciones para la
            protección de la cobertura arbórea de Asunción, adecuada a la Ley 4928/2013.
          </td>
        </tr>
      </tbody>
    </table>
  </div>

  <p>
    El plazo del artículo 20 corre desde el acta de inspección, no desde la presentación inicial.
    Describirlo de otro modo sería una lectura incorrecta de la norma. La taxonomía completa de las
    categorías de arbolado, con su justificación y sus límites, está en
    <a href="{{ '/emergencia-2026/taxonomia/' | relative_url }}">taxonomía de «reclamo de arbolado»</a>.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">6. Qué permite y qué no permite afirmar este registro</h2>

  <p>
    Los tres límites que siguen no son deudas pendientes ni trámites en curso: son el alcance del
    archivo. Se publican en el mismo lugar donde iría el dato que falta.
  </p>

  <h3>El registro no identifica árboles</h3>
  <p>
    Cada fila es un trámite —número, fecha, tipo, dependencia y estado—, sin coordenadas, especie ni
    identificador de ejemplar.
    <strong>Permite</strong> contar cuántos trámites de cada tipo se registraron.
    <strong>No permite</strong> saber cuántos árboles distintos había detrás de esos trámites.
  </p>

  <h3>El registro no vincula un reclamo con una caída</h3>
  <p>
    El temporal es del 8/12/2026 y el dataset corta el 11/09/2026; no hay ningún campo que conecte un
    pedido previo con un árbol caído.
    <strong>Permite</strong> afirmar que la demanda de poda y destronque existía y estaba registrada
    antes del temporal, con su volumen y su serie anual.
    <strong>No permite</strong> sostener que un árbol que cayó había sido reclamado, ni lo contrario.
  </p>

  <h3>El registro no prueba ejecución material</h3>
  <p>
    «Finalizado» es una clasificación administrativa del Departamento de Atención al Ciudadano, y el
    propio portal advierte que el texto libre puede describir casos en que «no se constató lo
    denunciado».
    <strong>Permite</strong> decir cuántos registros quedaron clasificados como finalizados:
    {{ r.kpis.finalizados | numero }} de {{ r.kpis.total | numero }}, y {{ servicio_finalizados | numero }} de {{ servicio.total | numero }} en el núcleo de arbolado.
    <strong>No permite</strong> decir cuántas podas se hicieron ni cuántos árboles siguieron en pie.
  </p>

  <h3>Otros límites del dato</h3>
  <ul>
    <li>No se registra de forma sistemática la fecha de resolución: no se puede medir cuánto tarda un reclamo en cerrarse.</li>
    <li>2023 no registra barrio y 2024 mezcla barrio con dirección; los conteos menores a cinco se omiten. No se publica un mapa territorial.</li>
    <li>El canal de ingreso —web, WhatsApp, teléfono— se pidió y no se entregó.</li>
    <li>Las categorías no estaban normalizadas en origen; los conteos dependen de cómo se cargó cada trámite.</li>
    <li>Una fila de 2025 figura sin número de reclamo: se cuenta en el total y se informa.</li>
  </ul>

  <div class="note">
    <strong>Lo que este archivo no afirma.</strong> No afirma que un reclamo previo causara o anticipara
    una caída, ni que una gestión fuera responsable de la emergencia. Tampoco afirma lo contrario. La
    secuencia documentada —demanda registrada, declaración oficial de capacidad insuficiente, temporal—
    se publica con fechas y fuentes para que el lector saque sus conclusiones, no para sustituirlas.
  </div>
</section>

<section class="home-section">
  <h2 class="section-title">Cómo se hizo</h2>
  <p>
    Las cifras de reclamos no están escritas a mano: se generan con un script sobre los cuatro archivos
    Excel entregados por la Municipalidad y se publican en JSON. Un verificador independiente relee los
    Excel y falla si una cifra no coincide con lo publicado. El código y el método están documentados
    junto al dataset.
  </p>
  <ul>
    <li><a href="https://datospublicos.muchotexto.net/datos/reclamos.json" target="_blank" rel="noopener noreferrer">Dataset de reclamos (JSON)</a></li>
    <li><a href="{{ '/emergencia-2026/taxonomia/' | relative_url }}">Taxonomía de arbolado y sus límites</a></li>
  </ul>

  <h3>Correcciones registradas</h3>
  <ul>
    <li>
      <strong>12/12/2026 — ranking de dependencias.</strong> El cálculo anterior omitía la dependencia
      de los 3.955 registros de 2024 por un error de lectura del encabezado. Corregido: Gestión
      Ambiental pasa a {{ r.por_dependencia[0].total | numero }} registros y Vigilancia a
      {{ r.por_dependencia[1].total | numero }}. El total de reclamos no estaba afectado.
    </li>
    <li>
      <strong>12/12/2026 — cifra de fallecidos.</strong> Un borrador de este trabajo interpretó el «al
      menos ocho» de DW (9/12) como perteneciente a otro temporal. La verificación mostró que DW cubre
      «la noche del martes», es decir el mismo evento. Se publican ambas cifras con su fecha: 8 el 9/12
      y 12 el 10/12, sin conteo institucional.
    </li>
    <li>
      <strong>12/12/2026 — Ordenanza 340/13.</strong> La versión anterior la fechaba el 2/10/2013, que es
      la sesión en que el Pleno dio entrada al mensaje. El texto de la ordenanza dice que se sancionó el
      18/12/2013.
    </li>
    <li>
      <strong>12/12/2026 — elección de Bello.</strong> Se eliminó la frase «asumió por sucesión como
      presidente de la Junta»: la fuente lo describe como suplente de Luis Fernando Bernal, electo
      intendente interino por la Junta el 27/8/2025.
    </li>
    <li>
      <strong>12/12/2026 — árboles caídos.</strong> Se retiró la cifra de «alrededor de 1.500» atribuida
      a la intendenta: su fuente no está archivada y no se puede transcribir.
    </li>
    <li>
      <strong>12/12/2026 — título.</strong> Se descartó «reclamos, advertencias y arbolado urbano»
      porque anticipaba una lectura de «tragedia anunciada». El título publicado describe el contenido.
    </li>
  </ul>
</section>

<div class="source-note" style="margin-top:2rem;">
  <p>
    <strong>Fuente:</strong> Departamento de Atención al Ciudadano, Municipalidad de Asunción, vía
    pedido de acceso a la información pública ID {{ a._meta.pedido }} (Ley 5282/2014), respondido
    mediante Memo D.A.C. N.º 34/2026. Datos anonimizados y agregados. Fecha de corte:
    {{ a._meta.fecha_corte }}.
  </p>
  <p>
    <strong>Proyecto independiente, no oficial.</strong> No pertenece a la Municipalidad de Asunción ni
    a ninguna fuerza política. Las citas de funcionarios, concejales y legisladores se reproducen como
    declaraciones con fuente y fecha; este archivo no evalúa gestiones ni atribuye responsabilidad por
    la emergencia.
  </p>
  <p>
    <strong>Correcciones.</strong> Esta página se publica con el registro disponible al 12/12/2026. Si se
    incorpora documentación posterior, se agrega como actualización fechada, sin reescribir lo
    publicado. Los errores detectados se corrigen y se registran en la sección «Cómo se hizo».
  </p>
</div>
