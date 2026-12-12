# Created and owned by Shoukhin.
import argparse,json,subprocess
from pathlib import Path
from core import run,synthesize
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--piper");p.add_argument("--model");p.add_argument("--output");a=p.parse_args()
    try:
        d=json.loads(Path(a.input).read_text(encoding="utf-8"));opts=[a.piper,a.model,a.output]
        if any(opts) and not all(opts):raise ValueError("all execution flags required")
        print(json.dumps(synthesize(d,*opts) if all(opts) else run(d),indent=2))
    except (ValueError,TypeError,KeyError,OSError,subprocess.SubprocessError):p.error("narration request failed")
if __name__=="__main__":main()
