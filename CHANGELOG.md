# Changelog

## 0.5.2 · 2026-12-29 · publicada en PyPI

- **Los datos se pueden descargar aunque Harvard Dataverse esté caído.** Se pregunta primero a Dataverse y, si falla,
  los mismos archivos vienen de [parlaibero-datos](https://github.com/rodrodr/parlaibero-datos), una copia exacta que
  se comprueba con el mismo MD5. `download_data` devuelve `files_from_mirror` y la cita sigue siendo la del DOI.
  Requiere `parlaibero-mcp>=0.6.4`.

## Extensión de Claude Desktop · 2026-12-29

`extension/`: el conector (0.5.1, sin cambios) en un archivo `.mcpb` que se instala en Claude Desktop con doble clic,
adjunto a la *release* de GitHub. El LÉAME lo pone como primera opción.

## 0.5.1 · 2026-12-21 · publicada en PyPI

- **Las variantes con `+` cuentan cada ocurrencia una vez**, con el motor de parlaibero-mcp 0.6.2. Hasta la 0.6.1,
  un tramo de texto que encontraban varias variantes contaba una vez por cada una: así pasaba en `term_frequency`,
  `ngram_viewer`, `term_counter` y en el umbral `min_occurrences` de `library_create`. Las descripciones de esas
  herramientas ya no dicen que `+` «suma», y advierten que no hace falta añadir variantes de tilde o de mayúsculas.
  Por eso el requisito sube a `parlaibero-mcp>=0.6.2`.
- Los enlaces al explorador apuntan a luz-explora.parlaibero.es.

## 0.5.0 · 2026-10-27 · publicada en PyPI

Las redes de parlaibero-mcp 0.6 y la lectura de sus temas (requiere `parlaibero-mcp>=0.6.1,<0.7`): tres redes que
responden a preguntas distintas y no se mezclan, y tres herramientas para leer los temas de la de palabras.

- `cooccurrence_network` (**cambia la interfaz**: ya no recibe `entities`) es ahora la red de PALABRAS: las
  palabras características de la biblioteca (su léxico contra el resto de Luz y Taquígrafos, G² con signo
  ≥ 10,83), unidas cuando aparecen en la misma intervención o fragmento más de lo esperado, y agrupadas en
  temas con Leiden; el método del Diarios Explorer. Por tema, sus palabras, su cobertura, las palabras de cada
  partido por cada mil que dice y las intervenciones que leer primero. Palabras sueltas: no hay publicada una
  tabla de expresiones multipalabra para este corpus, así que la herramienta no la busca. Solo filas de habla
  (`dm_speech = 1`).
- `comention_network` (nueva) es la antigua red de entidades, solo para personas e instituciones: el tipo
  `concepto` desaparece y se rechaza (las palabras e ideas van a `cooccurrence_network`).
- Las tres redes, `mention_network` incluida, reciben `layout` (`force`, `clusters` o `rings`, el trazado
  centrífugo del Diarios Explorer), `max_node_size` y `max_edge_width`; la página permite cambiarlos.
- **Lectura de los temas** de una red de palabras, en tres herramientas nuevas que agrupan por `reg_family` por
  defecto y no llaman a ningún modelo de lenguaje:
  - `theme_dossier`: la evidencia de cada tema (palabras, quién lo sostiene, perfil por año, las palabras de cada
    grupo dentro del tema, su estabilidad y una muestra de pasajes del Diario) y una plantilla de codebook;
  - `check_codebook`: comprueba literalmente contra el Diario las citas del codebook que escribe el agente y saca
    una muestra ciega para medir su acuerdo con una persona (κ de Cohen);
  - `theme_report`: el informe que interpreta los temas para quien investiga. El agente escribe el texto, con
    marcadores en lugar de cifras y referencias a las citas del codebook; el motor pone las cifras, vuelve a
    comprobar las citas y genera el `.md` y el `.html`, con tres figuras y sus tablas.
- El recurso `luz://methods/networks` documenta las tres redes y la lectura de temas (§ 4), con una nota sobre lo que
  cambia en esta colección.

## 0.4.0 · 2026-10-19 · publicada en PyPI

- `transpartisan_cosigning` (**cambia la interfaz**: desaparece `threshold`): cada medida es unipartidista,
  bipartidista o multipartidista según el número efectivo de partidos (NEP, Laakso y Taagepera 1979) de sus
  firmantes: < 1,5, de 1,5 a < 2,5, ≥ 2,5. Sustituye al umbral de cuota de cofirmantes de otros partidos, tomado
  de un marco bipartidista que no encaja en una cámara de muchos partidos. Nuevos campos: `coalitions` y
  `mean_nep` por legislatura, tipo y tema; `signed_uni/bi/multi`, `mean_nep_signed` y `mean_nep_first_signed`
  por diputado.
- `homophily`: díadas, pruebas QAP y logit solo entre los diputados que firmaron alguna de las medidas
  (`deputies_who_signed`). Los que no firmaron ninguna aportaban ceros estructurales y, en 1936-1939 (181 de
  501), separaban el logit. Sus coeficientes coinciden ahora con los de R hasta 0,00005.
- `analysis/inferencia_redes/`: la homofilia y los roles de intermediación, comprobados con MRQAP, ERGM de dos
  modos y permutaciones (informe en `INFORME.md`). En el repositorio, no en el paquete.
- El sdist excluye `analysis`, `.claude` y los `.DS_Store`; `.gitignore` ignora los dos últimos.
  `CITATION.cff` al día (seguía en 0.1.0).

## 0.3.0 · 2026-10-18 · publicada en PyPI

- `connectedness`: la medida de *legislative connectedness* de Fowler (2006, *Political Analysis* 14: 456-487),
  calculada desde las firmas de Afinidades, una red por legislatura. Fuerza del vínculo del cofirmante al
  primer firmante = Σ 1/cofirmantes de cada medida (con las firmas ilegibles y las declaradas en las listas
  truncadas); distancia = 1/fuerza; caminos mínimos (Dijkstra); inversa de la distancia media desde el resto
  de la Cámara, con la corrección de Wasserman y Faust para el alcance incompleto. Ranking, vínculos más
  fuertes, los apoyos más cercanos de un diputado, correlación con las centralidades publicadas y
  exportación a CSV o GraphML. Opción no dirigida con la ponderación de Newman (2001).
- Cinco medidas de grupos en la red, calculadas desde las firmas, una red por legislatura, con los grupos del
  registro (partido, familia, ideología, distrito o región histórica):
  - `brokerage_roles`: roles de intermediación de Gould y Fernandez (1989) en la red de apoyo (coordinador,
    consultor, representante, guardián, enlace), con valores esperados y z de su modelo nulo. Recuentos,
    esperados y z comprobados contra `sna::brokerage` de R.
  - `transpartisan_cosigning`: cofirma entre grupos como indicador diádico agregado al diputado y a la cámara
    (en la línea de Harbridge 2015), más la coalición de cada medida. Reproduce 1 − `party_frac_partido`.
  - `homophily`: probabilidad de vínculo condicionada a compartir atributos, con QAP y logit diádico con
    efectos fijos de actividad; exporta las díadas para un ERGM.
  - `block_density`: densidades intra- e interbloque, imagen al umbral de la densidad global (Alemán y Calvo 2013).
  - `assortativity`: asortatividad nominal de Newman (2003) con error típico jackknife, y la escalar de la ideología.

## 0.2.0 · 2026-10-14 · publicada en PyPI

Sobre el motor parlaibero-mcp 0.5.

- `cooccurrence_network` y `mention_network` sobre una biblioteca, con los grupos de esta colección
  (`party`, `party_family`, `ideology` y los `reg_*` del registro; por defecto `reg_family`). No hay variable
  de sexo, así que los homónimos se separan por el nombre de pila o el partido escritos junto al apellido.
- Recurso `luz://methods/networks` con el método.

## 0.1.0 · 2026-10-04

Primera versión (plan: `docs/PLAN_mcp.md`).

- Perfil de Luz y Taquígrafos V3 sobre el motor de parlaibero-mcp 0.4: las herramientas de discurso,
  bibliotecas y exportación, con `party_family`, `ideology` y las etiquetas del registro (`reg_*`).
- Tablas de Afinidades Elegidas 2.0 y nueve herramientas: medidas y firmas, red de coautorías,
  métricas y roles publicados, y discurso × red.
- Comprobaciones en cada carga: las cifras publicadas, los enlaces de las medidas al Diario (fecha y
  defensor) y el grado de cada diputado, recalculado desde la lista de aristas.
- Bibliotecas para el explorador de Luz con los números de fila de la V3, comprobadas contra su motor real.
