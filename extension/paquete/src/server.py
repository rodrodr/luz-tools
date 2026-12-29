"""Arranque de la extensión: sirve el conector luz-mcp, que instala uv desde PyPI."""
import sys

from luz_mcp.cli import main

if __name__ == "__main__":
    sys.exit(main([]))
