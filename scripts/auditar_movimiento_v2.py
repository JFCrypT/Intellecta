"""Audita cambios del contenido sin modificar las imágenes presentadas."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def main():
    # Cada renderer histórico importa un módulo local llamado render/model.
    # Aislar procesos para no confundir módulos entre episodios.
    results = {}
    for path in sorted(ROOT.glob("episodes/*/produccion/render_v2.py")):
        ep = path.parent.parent.name
        code = (
            "import json, render_v2 as r; "
            "from src.produccion.revision_didactica import scene_content_pixel_change as check; "
            "print(json.dumps([check(r.original.frame,i,r.EPID) "
            "for i in range(1,len(r.SCENES)+1)]))"
        )
        output = subprocess.check_output([sys.executable, "-c", code], cwd=path.parent, text=True)
        results[ep] = json.loads(output.strip().splitlines()[-1])
    report = {
        "version": "v2.0", "metric": "content_pixel_change",
        "samples": [0.4, 0.75, 1.0],
        "semantic_animation_verified": False,
        "frames": sum(map(len, results.values())),
        "changed": sum(sum(v) for v in results.values()),
        "episodes": results,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
if __name__ == "__main__":
    main()
