---
layout: page
title: "Taxonomía de «reclamo de arbolado»"
permalink: /emergencia-2026/taxonomia/
description: "Por qué diez categorías del registro municipal no se suman: servicio, autorización, denuncia, evaluación e incidente. Cifras, definiciones y límites."
last_modified_at: 2026-12-12
---

{% assign a = site.data.arbolado %}
{% assign r = site.data.reclamos %}
{% assign servicio = a.grupos | where: "grupo", "servicio" | first %}
{% assign autorizaciones = a.grupos | where: "grupo", "autorizaciones" | first %}
{% assign otros = a.grupos | where: "grupo", "otros" | first %}

<p class="page-description">
  El dataset municipal no tiene una categoría «arbolado». Tiene diez que mencionan árboles, poda o
  destronque, y no son equivalentes entre sí. Esta página explica qué mide cada una, cómo se agrupan y
  por qué la cifra que encabeza el archivo es {{ servicio.total | numero }}, no la suma de las diez.
</p>

<section class="home-section">
  <h2 class="section-title">El problema</h2>
  <p>
    Una <strong>solicitud de servicio</strong> pide que el Municipio pode o corte algo. Una
    <strong>autorización</strong> pide permiso para que el particular lo haga. Una
    <strong>denuncia</strong> avisa que alguien ya lo hizo sin permiso. Una
    <strong>evaluación técnica</strong> pide un dictamen. Un <strong>reporte de incidente</strong>
    informa de un árbol ya caído o de ramas en la vía.
  </p>
  <p>
    Todas se registran con el mismo formato. Sumarlas produce un número grande y una afirmación falsa:
    que hay {{ a.total_registros_arbolado | numero }} «reclamos de arbolado», como si fueran la misma cosa. Por
    eso la página nunca usa esa suma como titular.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">Las categorías, una por una</h2>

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
          <th>Pendientes</th>
          <th>Finalizados</th>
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
            <td>{{ c.por_estado.PENDIENTE | default: 0 | numero }}</td>
            <td>{{ c.por_estado.FINALIZADO | default: 0 | numero }}</td>
          </tr>
          {% endfor %}
        {% endfor %}
        <tr>
          <td><strong>Total de las diez</strong></td>
          <td><strong>{{ a.total_registros_arbolado | numero }}</strong></td>
          <td colspan="6"></td>
        </tr>
      </tbody>
    </table>
  </div>

  <p class="dash-note">
    * 2026 llega solo hasta el {{ a._meta.fecha_corte }}: no es un año completo. «Pendientes» y
    «Finalizados» no suman el total porque algunas filas figuran como anuladas o de prueba; se
    conservan en el total y no se reclasifican.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">Los tres grupos publicables</h2>

  <h3>A. Núcleo de servicio — {{ servicio.total | numero }}</h3>
  <p>
    {% for c in servicio.categorias %}{{ c.etiqueta }} ({{ c.total | numero }}){% unless forloop.last %} más {% endunless %}{% endfor %}.
    Es la <strong>demanda de intervención municipal</strong> sobre el arbolado de la vía pública: el
    vecino pide que el Municipio actúe. Es el único grupo que mide directamente cuánta gente pidió una
    intervención, y por eso encabeza el archivo.
  </p>

  <h3>B. Autorizaciones — {{ autorizaciones.total | numero }}</h3>
  <p>
    {% for c in autorizaciones.categorias %}{{ c.etiqueta }} ({{ c.total | numero }}){% unless forloop.last %} más {% endunless %}{% endfor %}.
    No son pedidos de servicio: son pedidos de <strong>permiso</strong> para que el particular
    intervenga. Se publican separadas porque un aumento de autorizaciones no significa más demanda de
    poda municipal; puede significar lo contrario.
  </p>

  <h3>C. Otros — {{ otros.total | numero }}</h3>
  <p>
    Poda en propiedad privada, denuncias por poda o destronque ilegal, evaluación fitosanitaria,
    retiro de ramas y árbol caído. Se muestran desagregados: agruparlos en un solo «otros» ocultaría que
    una denuncia y un árbol caído no son lo mismo.
  </p>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Subgrupo</th>
          <th>Categorías</th>
          <th>Total</th>
        </tr>
      </thead>
      <tbody>
        {% for c in otros.categorias %}
        <tr>
          <td>{{ c.etiqueta }}</td>
          <td>{{ c.categoria }}</td>
          <td>{{ c.total | numero }}</td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</section>

<section class="home-section">
  <h2 class="section-title">Qué usa el archivo</h2>

  <div class="table-wrap">
    <table class="dash-table">
      <thead>
        <tr>
          <th>Uso</th>
          <th>Cifra</th>
          <th>% del dataset ({{ r.kpis.total | numero }})</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Titular del archivo</td>
          <td>{{ servicio.total | numero }}</td>
          <td>{{ servicio.total | times: 100.0 | divided_by: r.kpis.total | decimal: 1 }} %</td>
        </tr>
        <tr>
          <td>Categoría individual más frecuente</td>
          <td>{{ a.titular.total | numero }}</td>
          <td>{{ a.titular.pct_sobre_total | decimal: 1 }} %</td>
        </tr>
        <tr>
          <td>Las diez categorías (contexto)</td>
          <td>{{ a.total_registros_arbolado | numero }}</td>
          <td>{{ a.total_registros_arbolado | times: 100.0 | divided_by: r.kpis.total | decimal: 1 }} %</td>
        </tr>
      </tbody>
    </table>
  </div>

  <p>
    <strong>Regla de redacción:</strong> el titular dice «{{ servicio.total | numero }} pedidos de poda y
    destronque en la vía pública registrados entre 2023 y el {{ a._meta.fecha_corte }}», no
    «{{ a.total_registros_arbolado | numero }} reclamos de arbolado». Cuando se cita {{ a.titular.total | numero }}, se
    dice «la categoría individual más frecuente del dataset», que es un hecho verificado.
  </p>
</section>

<section class="home-section">
  <h2 class="section-title">Lo que la taxonomía no permite afirmar</h2>

  <ol>
    <li>
      <strong>No identifica árboles.</strong> Un registro es un trámite con número, fecha, tipo y
      dependencia; no tiene coordenadas, especie ni identificador de ejemplar. No se puede cruzar «este
      reclamo» con «este árbol que cayó».
    </li>
    <li>
      <strong>No prueba ejecución.</strong> «Finalizado» es una clasificación administrativa. En el
      núcleo de servicio, {{ servicio.total | numero }} pedidos tienen
      {{ servicio.categorias[0].por_estado.FINALIZADO | plus: servicio.categorias[1].por_estado.FINALIZADO | default: 0 }}
      clasificados como finalizados. Eso no significa que solo se hayan podado esos árboles: significa
      que esos registros quedaron cerrados en el sistema de atención. La ejecución material la registran
      otras dependencias, que no están en este dataset.
    </li>
    <li><strong>No mide gravedad.</strong> Una poda de una rama y un destronque de urgencia comparten categoría.</li>
    <li>
      <strong>No permite atribuir la caída del 8/12/2026 a un reclamo previo.</strong> Nadie registró
      «árbol X». Es el límite central de todo el archivo.
    </li>
  </ol>
</section>

<div class="source-note" style="margin-top:2rem;">
  <p>
    <strong>Fuente:</strong> Departamento de Atención al Ciudadano, Municipalidad de Asunción, pedido
    {{ a._meta.pedido }} (Ley 5282/2014), Memo D.A.C. N.º 34/2026. Corte:
    {{ a._meta.fecha_corte }}. Proyecto independiente, no oficial.
  </p>
  <p>
    <a href="{{ '/emergencia-2026/' | relative_url }}">Volver al Archivo Ciudadano de la Emergencia</a>.
  </p>
</div>
