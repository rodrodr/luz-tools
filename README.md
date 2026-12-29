# luz-mcp · Segunda República

**Español** · [English](#english)

Servidor MCP para consultar, desde Claude, ChatGPT, Cursor, Antigravity, OpenCode o cualquier
asistente de IA compatible, dos conjuntos de datos del Congreso de los Diputados de la Segunda
República española:

- **[Luz y Taquígrafos](https://doi.org/10.7910/DVN/THQCMI)**: los debates del pleno de 1931 a 1939,
  más cinco sesiones del exilio en 1945. Son 121 700 filas en 755 sesiones, cada intervención con su
  diputado.
- **[Afinidades Elegidas](https://doi.org/10.7910/DVN/CGOCUS)**: las 1 560 iniciativas firmadas
  colectivamente, con su texto íntegro, sus 13 028 firmas, la red de coautorías y sus métricas de
  red publicadas.

Los dos están en Harvard Dataverse con licencia CC BY 4.0 (si no responde, el servidor los baja de una
[copia exacta](https://github.com/rodrodr/parlaibero-datos)), y los cruza: de una medida
salta al debate en que se leyó y se defendió, y de la posición de un diputado en la red, a lo que
dijo en el pleno.

## Instalación

**Claude Desktop, sin Terminal**

1. [**Descargue la extensión**](https://github.com/rodrodr/luz-tools/releases/latest/download/Luz-y-Taquigrafos.mcpb) (Mac y Windows).
2. Ábrala con doble clic. Si no responde, arrástrela a la ventana de Claude.
3. Pulse «Instalar» y pida, por ejemplo: *«Descarga los datos y dime cómo evoluciona “reforma agraria” frente a “orden público” entre 1931 y 1936»*.

No hace falta instalar nada más: Claude pone Python. La primera vez tarda un poco, mientras baja el conector.

- **Para actualizar**, descargue otra vez la extensión y ábrala.
- **Si ya lo tenía configurado a mano**, quite antes su bloque de `claude_desktop_config.json`; si no, aparecerá dos veces.
- **En cuentas Team o Enterprise**, la organización puede tener bloqueadas las extensiones. Pida que la autoricen o use la configuración a mano.

**Los demás programas** necesitan [uv](https://docs.astral.sh/uv/getting-started/installation/). El paquete está en
[PyPI](https://pypi.org/project/luz-mcp/), así que no hace falta clonar nada.

**Claude Code**

```bash
claude mcp add luz -s user -- uvx luz-mcp
```

**Codex CLI**

```bash
codex mcp add luz -- uvx luz-mcp
```

**ChatGPT de escritorio** y **Codex** comparten un mismo archivo de configuración,
`~/.codex/config.toml`. La orden anterior lo escribe; también puede añadirse a mano:

```toml
[mcp_servers.luz]
command = "uvx"
args = ["luz-mcp"]
```

ChatGPT en la web solo admite servidores remotos, así que no puede usar este.

**VS Code**

```bash
code --add-mcp '{"name":"luz","command":"uvx","args":["luz-mcp"]}'
```

**OpenCode** (`~/.config/opencode/opencode.json`, dentro del bloque `"mcp"`, junto a los servidores
que ya tenga):

```json
{
  "mcp": {
    "luz": { "type": "local", "command": ["uvx", "luz-mcp"], "enabled": true }
  }
}
```

**Antigravity** (`~/.gemini/config/mcp_config.json`, o *MCP Servers → Manage → View raw config*),
**Claude Desktop** sin la extensión (`claude_desktop_config.json`), **Cursor** (`~/.cursor/mcp.json`), **Gemini CLI**
(`~/.gemini/settings.json`), **Windsurf** y la mayoría de los demás clientes usan este bloque:

```json
{
  "mcpServers": {
    "luz": {
      "command": "uvx",
      "args": ["luz-mcp"]
    }
  }
}
```

Hay que reiniciar el cliente después de cambiar la configuración. Las aplicaciones de escritorio no
siempre ven el `PATH` de la terminal: si el servidor no arranca, cambie `"uvx"` por la ruta completa
que da `which uvx` (por ejemplo, `/Users/usted/.local/bin/uvx`).

Los datos se descargan una vez, con la herramienta `download_data` o desde la terminal. Son unos
210 MB y se guardan en `~/.luz`, o en la carpeta que indique `LUZ_HOME`. Con modelos locales, que
son más lentos, conviene descargarlos desde la terminal para no chocar con el tiempo de espera del
cliente:

```bash
uvx luz-mcp download
```

## Qué se puede preguntar

- *«¿Cómo evoluciona "reforma agraria" frente a "orden público" entre 1931 y 1936?»*: `ngram_viewer`
- *«¿Qué familias políticas hablan más de lo que les corresponde por escaños en las Constituyentes?»*:
  `share_of_voice`
- *«¿Qué palabras distinguen a los socialistas de los conservadores, sin la presidencia?»*:
  `distinctive_words`
- *«Busca las enmiendas de tema agrario defendidas en el pleno y enséñame el debate»*:
  `search_measures` y `get_measure`
- *«¿Entre qué familias se firman más iniciativas conjuntas en la segunda legislatura?»*:
  `cross_group_coauthorship`
- *«¿Quiénes reciben el apoyo más estrecho de sus colegas en las Constituyentes, y quién los apoya?»*:
  `connectedness`
- *«¿Quién hace de puente entre partidos al firmar iniciativas, y qué parte de las cofirmas cruza de
  partido en cada legislatura?»*: `brokerage_roles` y `transpartisan_cosigning`
- *«¿Firman más juntos los diputados del mismo distrito que los del mismo partido? ¿Cuánto se cierra
  cada familia sobre sí misma?»*: `homophily`, `block_density` y `assortativity`
- *«¿Hablan distinto en el pleno los diputados que articulan la red y los que se quedan en su
  partido?»*: `speech_by_network` y `distinctive_words`
- *«En los debates de la reforma agraria, ¿de qué temas se habla y qué grupos hablan más de cada uno?»*:
  `library_create` y `cooccurrence_network`
- *«¿Cómo se argumenta cada uno de esos temas, y con qué palabras del Diario? Hazme un informe que lo
  explique»*: `theme_dossier`, `check_codebook` y `theme_report`
- *«¿Qué personas e instituciones se mencionan juntas en esos debates, y cuáles mencionan más las
  izquierdas que las derechas?»*: `comention_network`
- *«¿Quién nombra a quién en esos debates, y cuánto se nombran los grupos entre sí?»*: `mention_network`

## Herramientas

| grupo | herramientas |
|---|---|
| datos | `list_datasets` · `download_data` · `get_documentation` · `how_to_cite` · `describe_data` |
| discurso | `coverage` · `ngram_viewer` · `term_counter` · `term_frequency` · `share_of_voice` · `distinctive_words` · `kwic` · `collocations` · `search_text` · `get_intervention` · `get_session` |
| bibliotecas | `library_create` · `library_describe` · `library_edit` · `library_combine` · `library_rebuild` · `library_delete` · `library_export` · `library_import` |
| medidas | `search_measures` · `get_measure` |
| red | `coauthorship_network` (exporta GraphML o CSV para Gephi, igraph o R) · `deputy_neighbors` · `cross_group_coauthorship` |
| métricas | `network_metrics` · `structural_roles` (las publicadas, sin recalcular) · `connectedness` (Fowler 2006, calculada aquí desde las firmas; exporta CSV o GraphML) |
| grupos en la red | `brokerage_roles` (roles de Gould y Fernandez) · `transpartisan_cosigning` (cofirma entre partidos, familias o regiones) · `homophily` (homofilia diádica, con QAP) · `block_density` (densidades intra- e interbloque e imagen) · `assortativity` (asortatividad nominal de Newman). Calculadas aquí desde las firmas, una red por legislatura |
| discurso × red | `speech_by_network` · `deputy_profile` |
| redes sobre una biblioteca | `cooccurrence_network` (palabras que aparecen juntas, agrupadas en temas) · `comention_network` (personas e instituciones mencionadas en la misma intervención) · `mention_network` (quién nombra a quién en el pleno). Escriben una página HTML interactiva, CSV, JSON y un resumen en la carpeta absoluta que se indique; el método está en el recurso `luz://methods/networks` |
| lectura de temas | `theme_dossier` (la evidencia para leer cada tema de una red de palabras) · `check_codebook` (las citas del codebook, contra el Diario; muestra ciega y acuerdo con una persona) · `theme_report` (el informe que interpreta los temas, en `.md` y `.html`, con cifras y citas comprobadas por el motor) |
| reproducibilidad | `query_sql` (SQL de solo lectura) · `export_result` · `query_log` |

## Lo que conviene saber

- **No hay variable de sexo** en ninguno de los dos conjuntos, así que nada se desglosa por sexo.
- **No todo es discurso.** `SUMARIO`, el sumario de cada sesión, y `COMENTARIOS`, que son documentos
  leídos, votaciones y la narración del Diario, son `dm_speech = 0`.
- **Hay dos juegos de etiquetas.** El de Luz y Taquígrafos (`party`, `party_family`, `ideology`) y el
  del registro revisado de Afinidades (`reg_party`, `reg_family`, `reg_ideology`). Para comparar voz
  y escaños se usan los segundos, porque son los que comparte la lista de miembros. Los ministros
  que hablan en una legislatura en la que no tenían escaño no tienen etiqueta de registro.
- **La misma legislatura se rotula distinto.** Luz y Taquígrafos dice 1933-1935 y Afinidades,
  1933-1936.
- **Las métricas y roles de red son los publicados.** Al cargar los datos, el grado de cada
  diputado se recalcula desde la lista de aristas y se comprueba que coincide.
- **`connectedness` sí se calcula aquí,** con la medida de Fowler (2006, *Political Analysis* 14: 456-487):
  cada cofirmante apoya al primer firmante con una fuerza de 1/(número de cofirmantes) por medida, la
  distancia es la inversa de esa fuerza y la puntuación es la inversa de la distancia media más corta
  desde el resto de la Cámara, una red por legislatura. El primer firmante hace de *sponsor*: su firma
  es siempre la del `id_dip_primer_autor`, el orden casi nunca es alfabético y defiende la medida en el
  85 % de las defendidas (Afinidades v3). Las firmas ilegibles y el «Siguen las firmas hasta N» cuentan en el número de
  cofirmantes. Como nadie es alcanzable desde todos los demás miembros, la puntuación lleva la
  corrección de Wasserman y Faust, que coincide con la de Fowler cuando el alcance es completo. Quien
  nunca firmó primero, o cuyas medidas nadie más firmó, no recibe apoyo y puntúa 0.
  `ties="undirected"` usa la ponderación de Newman (2001) entre todos los firmantes.
- **Las medidas de grupo también se calculan aquí,** sobre dos redes hechas con las mismas medidas: la
  no dirigida (cada par de firmantes, que es la lista de aristas publicada) y la dirigida (del cofirmante
  al primer firmante). Los grupos son los del registro para esa legislatura: partido, familia, ideología,
  distrito o región histórica (la que Afinidades asigna a cada distrito; Ceuta y Melilla quedan cada una
  como la suya). Las definiciones se han comprobado contra lo publicado: la cofirma entre partidos de
  cada diputado es exactamente 1 − `party_frac_partido`, y los roles de Gould y Fernandez coinciden con
  la función `brokerage` del paquete `sna` de R.
  - `brokerage_roles` cuenta los caminos abiertos a → b → c de la red de apoyo. Los z siguen el modelo
    nulo de Gould y Fernandez (1989), una red aleatoria de la misma densidad, que no descuenta la
    actividad y supone vínculos independientes: léanse como orden más que como significación. No son los
    seis roles publicados por Afinidades.
  - `transpartisan_cosigning` clasifica cada medida como unipartidista, bipartidista o multipartidista
    por el número efectivo de partidos (NEP) de sus firmantes (Laakso y Taagepera 1979): por debajo de 1,5,
    de 1,5 a menos de 2,5, y desde 2,5, es decir, el NEP redondeado. Una firma suelta de otro partido no
    hace bipartidista una medida (6 + 1 firmantes dan NEP 1,32). Harbridge (2015) estudia una cámara de dos
    partidos; este corte para una cámara de muchos es nuestro. Además da el indicador diádico de
    Harbridge (la parte de las cofirmas que cruzan de grupo) agregado al diputado y a la cámara. Los
    rankings de diputados ordenan por el exceso sobre lo que obliga el tamaño de su grupo y dejan fuera
    los grupos de menos de tres.
  - `homophily` estima la probabilidad de vínculo entre dos diputados según compartan partido, familia,
    ideología, distrito o región, con pruebas QAP y un logit diádico que fija la actividad de ambos. Solo
    entran los diputados que firmaron alguna de las medidas: quien no firmó ninguna no puede tener
    vínculos. Los errores típicos del logit son ingenuos; para un modelo completo se exportan las díadas y
    se ajusta un ERGM. MRQAP y ERGM confirman la homofilia
    ([`analysis/inferencia_redes/INFORME.md`](https://github.com/rodrodr/luz-tools/blob/main/analysis/inferencia_redes/INFORME.md)). **No hay variables de género, raza ni comisión,** así que la homofilia por ellas no se puede
    estimar.
- **Algunas listas de firmas están truncadas en el Diario,** y a esas medidas les faltan aristas.
- **`mention_network` no puede separar homónimos por sexo,** porque no hay variable de sexo. Los separa
  por el nombre de pila o el partido escritos junto al apellido; lo que sigue siendo ambiguo se lista
  aparte y no se asigna. Las acotaciones del Diario entre paréntesis («(El Sr. X: …)») no cuentan.
- **Tres redes sobre una biblioteca, que no se mezclan:** `cooccurrence_network` (palabras que aparecen
  juntas, agrupadas en temas; palabras sueltas, porque no hay publicada una tabla de expresiones
  multipalabra para este corpus), `comention_network` (personas e instituciones mencionadas en la misma
  intervención) y `mention_network` (quién nombra a quién).
- **Los temas de una red de palabras hay que leerlos.** `theme_dossier` da la evidencia de cada tema,
  `check_codebook` comprueba contra el Diario las citas del codebook que escribe el agente y saca una muestra
  ciega para medir el acuerdo con una persona, y `theme_report` escribe el informe que los interpreta, con las
  cifras y las citas que pone y comprueba el motor. El servidor no llama a ningún modelo de lenguaje.
- **La presidencia queda fuera de `speech_by_network` por defecto.** No firma iniciativas, así que
  aparece entre los diputados aislados de la red, pero habla en todas las sesiones para dar la
  palabra.
- **Bibliotecas y explorador.** Las bibliotecas se exportan para el
  [explorador de Luz y Taquígrafos](https://luz-explora.parlaibero.es/) con los números de
  fila de la **versión 3**. Hay que importarlas allí con el CSV de la versión 3 cargado: el
  explorador acepta también la versión 2, y en ella los mismos números son otras intervenciones.

## Cómo está hecho

luz-mcp es un perfil del motor de [parlaibero-mcp](https://github.com/rodrodr/parlaibero-tools), el
servidor de los 16 parlamentos iberoamericanos. La búsqueda, los recuentos, las bibliotecas y la
exportación son el mismo código. Este paquete añade:

- cómo se leen los dos conjuntos;
- las tablas de Afinidades;
- las herramientas de medidas y red.

```bash
uv run --with pytest pytest     # pruebas sin red
```

**Al publicar una versión nueva de los datos en Dataverse**, hay que actualizar también la copia que usa el conector
cuando Dataverse no responde: `uv run construir.py --publicar LT AE` en
[`parlaibero-datos`](https://github.com/rodrodr/parlaibero-datos#al-publicar-una-versión-nueva-en-dataverse). No hace
falta una versión nueva del conector.

## Cita y licencia

Cite cada conjunto con su versión (`how_to_cite`):

- Rodrigues-Silveira, R.; García-Díez, F.; Llamazares, I.; Martínez-Barahona, E.; Barreto Martín,
  E. (2026). *Luz y Taquígrafos: Parliamentary Debates in the Second Spanish Republic, 1931–1945*.
  Harvard Dataverse. https://doi.org/10.7910/DVN/THQCMI
- Rodrigues-Silveira, R.; García-Díez, F.; Llamazares, I.; Martínez-Barahona, E.; Barreto Martín,
  E. (2026). *Afinidades Elegidas: Parliamentary Cosponsorship Networks of the Spanish Second
  Republic (1931-1939)*. Harvard Dataverse. https://doi.org/10.7910/DVN/CGOCUS

El código tiene licencia MIT, y los datos, CC BY 4.0.

---

## English

An MCP server to query two datasets on the Congress of Deputies of the Spanish Second Republic
from Claude, ChatGPT, Cursor, Antigravity, OpenCode or any MCP-capable assistant:

- **[Luz y Taquígrafos](https://doi.org/10.7910/DVN/THQCMI)**: the plenary debates, 1931-1939, plus
  five sessions in exile in 1945. That is 121,700 rows in 755 sessions, each intervention linked to
  its deputy.
- **[Afinidades Elegidas](https://doi.org/10.7910/DVN/CGOCUS)**: the 1,560 collectively signed
  initiatives, with their full text, 13,028 signatures, the co-authorship network and its published
  network metrics.

Both are in Harvard Dataverse under CC BY 4.0 (if it does not answer, the server downloads an
[exact copy](https://github.com/rodrodr/parlaibero-datos)), and the server joins them. From a measure it jumps
to the debate where the measure was read and defended; from a deputy's position in the network, to
what that deputy said on the floor.

**Claude Desktop, no terminal needed**

1. [**Download the extension**](https://github.com/rodrodr/luz-tools/releases/latest/download/Luz-y-Taquigrafos.mcpb) (Mac and Windows).
2. Double-click it. If nothing happens, drag it into the Claude window.
3. Click “Install” and ask, for example: *“Download the data and tell me how “reforma agraria” evolves against “orden público” between 1931 and 1936”*.

There is nothing else to install: Claude supplies Python. The first start takes a little longer, while it fetches the connector.

- **To update**, download the extension again and open it.
- **If you had already set it up by hand**, first remove its block from `claude_desktop_config.json`; otherwise it will appear twice.
- **On Team or Enterprise accounts**, the organisation may block extensions. Ask for it to be allowed, or configure the server by hand.

**Every other program** needs [uv](https://docs.astral.sh/uv/getting-started/installation/):

```bash
claude mcp add luz -s user -- uvx luz-mcp     # Claude Code
codex mcp add luz -- uvx luz-mcp              # Codex CLI and the ChatGPT desktop app
uvx luz-mcp download                          # the data, once (about 210 MB, in ~/.luz)
```

**OpenCode** (`~/.config/opencode/opencode.json`, inside the `"mcp"` block):

```json
{ "mcp": { "luz": { "type": "local", "command": ["uvx", "luz-mcp"], "enabled": true } } }
```

**VS Code**

```bash
code --add-mcp '{"name":"luz","command":"uvx","args":["luz-mcp"]}'
```

**Antigravity, Cursor, Gemini CLI, Windsurf** and most other clients:

```json
{ "mcpServers": { "luz": { "command": "uvx", "args": ["luz-mcp"] } } }
```

Restart the client after changing its configuration. If a desktop app cannot start the server,
replace `"uvx"` with the full path printed by `which uvx`. ChatGPT on the web only accepts remote
servers.

The tools are listed in the table above. What to keep in mind:

- **There is no sex variable.**
- **Not all rows are speech.** `SUMARIO` and `COMENTARIOS` rows have `dm_speech = 0`.
- **There are two sets of party labels.** Compare voice with seats using the `reg_*` labels, those
  of the revised register.
- **The two datasets label the second legislature differently:** 1933-1935 and 1933-1936.
- **The network metrics are the published ones,** checked on import against the edge list.
- **`connectedness` is computed here,** with Fowler's (2006) measure: each co-signatory supports the
  first signatory with strength 1/(co-signatories) per measure, distance = 1/strength, one network per
  legislature, corrected for deputies who cannot reach one another (Wasserman and Faust; equal to
  Fowler's when reach is complete). The first signatory stands for the sponsor.
- **The group measures are computed here too:** `brokerage_roles` (Gould and Fernandez; checked against
  R's `sna`), `transpartisan_cosigning` (each measure uni-, bi- or multipartisan by the effective number
  of parties of its signatories, < 1.5, 1.5 to < 2.5, ≥ 2.5, our cut-off for a chamber of many parties;
  plus Harbridge's 2015 dyadic indicator), `homophily` (dyadic, with QAP), `block_density` and
  `assortativity` (Newman). There is no gender, race or committee variable.
- **Some signature lists are truncated.**
- **The chair is left out of `speech_by_network` by default.** It signs no initiatives but speaks
  in every sitting.
- **Networks on a library, three kinds never mixed:** `cooccurrence_network` (words that occur together,
  clustered into themes; single words, since no table of multi-word expressions is published for this
  corpus), `comention_network` (people and institutions mentioned in the same intervention) and
  `mention_network` (who names whom). With no sex variable, `mention_network` tells namesakes apart by a
  given name or party written next to the surname, and lists the rest apart. Method: resource
  `luz://methods/networks`.
- **A word network's themes have to be read:** `theme_dossier` gives the evidence for each theme,
  `check_codebook` checks the agent's codebook against the Diario and draws a blind sample to measure
  agreement with a person, and `theme_report` writes the report that interprets the themes, with figures
  and quotes the engine fills and checks. No language model runs in the server.
- **Libraries are written for the Luz y Taquígrafos explorer with the row numbers of version 3.**
  Import them there only with the version 3 CSV loaded.

luz-mcp is a profile of the [parlaibero-mcp](https://github.com/rodrodr/parlaibero-tools) engine.
The code is MIT-licensed; the data are CC BY 4.0. Cite each dataset with its version.
