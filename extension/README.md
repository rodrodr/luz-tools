# Extensión de Claude para Luz y Taquígrafos

Instala el conector `luz-mcp` en Claude Desktop con un doble clic. No lleva código propio: pide a PyPI la versión fijada
en `paquete/pyproject.toml`, y Claude pone Python. La construye el programa de `parlaibero-tools`:

```bash
python3 ../../parlaibero_tools/extension/construir.py extension
```

`ficha.json` lleva los textos que enseña Claude y la lista de herramientas, que se contrasta con las del conector.
`paquete/manifest.json` se genera.

## Al publicar una versión nueva del conector

Después de subirla a PyPI, se cambian las dos cifras de `paquete/pyproject.toml` y:

```bash
python3 ../../parlaibero_tools/extension/construir.py extension --bloquear
gh release upload v<versión> extension/dist/Luz-y-Taquigrafos.mcpb
```

**Toda *release* nueva debe llevar el archivo, con ese mismo nombre**: la web y el LÉAME enlazan a
`releases/latest/download/Luz-y-Taquigrafos.mcpb`. Los límites conocidos están en el
[LÉAME de la extensión de ParlaIbero](https://github.com/rodrodr/parlaibero-tools/blob/main/extension/README.md).
