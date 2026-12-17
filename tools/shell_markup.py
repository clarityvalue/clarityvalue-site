"""Renders the shared nav and footer from site.js so every page carries them in its HTML."""
import json, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent

def shell():
    src = (ROOT / 'site.js').read_text()
    head = src.split("  /* the build bakes the shell")[0]
    js = head + "\n  console.log(JSON.stringify({nav: nav(), foot: foot()}));\n})();"
    out = subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    return d['nav'], d['foot']
