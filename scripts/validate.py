"""Validate the publishable package without connecting to customer accounts."""
import json,re,struct
from pathlib import Path
root=Path(__file__).resolve().parents[1]
market=json.loads((root/'.cursor-plugin/marketplace.json').read_text())
expected={'lordbase':'https://api.lordbase.com/e/v1/mcp/','syauth':'https://api.syauth.com/e/v1/assistant/mcp','nexrayon':'https://api.nexrayon.com/mcp'}
assert len(market['plugins'])==len(expected)
seen=set()
for entry in market['plugins']:
 name=entry['name'];assert name in expected and name not in seen;seen.add(name)
 folder=(root/entry['source']).resolve();assert folder.is_relative_to(root) and folder.is_dir()
 manifest=json.loads((folder/'.cursor-plugin/plugin.json').read_text())
 assert manifest['name']==name and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name)
 assert re.fullmatch(r'\d+\.\d+\.\d+',manifest['version']) and manifest['version']==entry['version']
 assert manifest['description'] and manifest['author']['name']=='Nexorix'
 assert manifest['mcpServers']=='mcp.json'
 config=json.loads((folder/'mcp.json').read_text())
 assert config=={'mcpServers':{name:{'url':expected[name]}}}
 logo=(folder/manifest['logo']).resolve();assert logo.is_relative_to(folder)
 png=logo.read_bytes();assert png[:8]==b'\x89PNG\r\n\x1a\n'
 width,height=struct.unpack('>II',png[16:24]);assert width==height and width>=128
 assert '## Connect' in (folder/'README.md').read_text()
for path in root.rglob('*'):
 if not path.is_file() or any(p in {'.git','dist'} for p in path.relative_to(root).parts):continue
 assert path.suffix not in {'.pem','.key'},path
 if path.suffix in {'.json','.md'}:
  text=path.read_text();assert not re.search(r'(?:lb_pat_|syat_|sk-proj-)[A-Za-z0-9_-]{20,}',text),path
print('Validated three plugin manifests, marketplace paths, HTTPS endpoints, logos and secret checks.')
