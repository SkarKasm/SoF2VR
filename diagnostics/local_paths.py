"""Machine-specific tool locations for the optional authoring scripts.

Nothing here is committed with real values. Each setting comes from an
environment variable, or from diagnostics/sof2vr.local.json (gitignored).
Copy diagnostics/sof2vr.local.example.json to sof2vr.local.json and fill in
the folders on your own machine.
"""
import json
import os
import sys
from pathlib import Path

_CONFIG = Path(__file__).resolve().parent / 'sof2vr.local.json'


def _config():
    try:
        return json.loads(_CONFIG.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return {}


def _setting(key, env):
    value = os.environ.get(env) or _config().get(key)
    return Path(value) if value else None


def python_lib():
    """Folder holding the extra Python packages (numpy, Pillow, ...), or None."""
    return _setting('assetPythonLib', 'SOF2_ASSET_PYTHON_LIB')


def add_python_lib():
    """Put the extra Python package folder first on sys.path, when one is set."""
    lib = python_lib()
    if lib and lib.is_dir() and str(lib) not in sys.path:
        sys.path.insert(0, str(lib))


def blender():
    """Path to blender.exe. Required only by scripts that export through Blender."""
    exe = _setting('blender', 'SOF2_BLENDER')
    if not exe:
        raise SystemExit('Set SOF2_BLENDER, or "blender" in %s (see sof2vr.local.example.json).' % _CONFIG.name)
    return str(exe)
