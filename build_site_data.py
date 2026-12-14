from pathlib import Path
import json
root=Path(__file__).resolve().parent
(root/'site/data.json').write_text(json.dumps(json.loads((root/'results/summary.json').read_text()),separators=(',',':'))+'\n')
