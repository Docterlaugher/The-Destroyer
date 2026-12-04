"""Create a self-contained offline index.html from the modular source. Standard-library only."""
from pathlib import Path
import re, base64, mimetypes, json
root=Path(__file__).resolve().parent
source=(root/'src'/'shell.html').read_text()
assets={p.name:'data:'+ (mimetypes.guess_type(p.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(p.read_bytes()).decode() for p in (root/'assets').iterdir() if p.is_file()}
source=source.replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'style.css').read_text()+'</style>')
for name,url in assets.items():source=source.replace('src="assets/'+name+'"','src="'+url+'"')
source=source.replace('<script src="src/renderer.js"></script>','<script>window.OFFLINE_ASSETS='+json.dumps(assets,separators=(',',':'))+';</script><script>'+ (root/'src'/'renderer.js').read_text()+'</script>')
for name in ['world','assets','progression','game']:
 source=source.replace(f'<script src="src/{name}.js"></script>','<script>'+ (root/'src'/f'{name}.js').read_text()+'</script>')
(root/'index.html').write_text(source)
