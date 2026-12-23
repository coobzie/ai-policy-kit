from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parent.parent

with open(ROOT / 'profiles/example-small-company.yaml') as f:
	profile = yaml.safe_load(f)

env = Environment(
	loader=FileSystemLoader(str(ROOT / 'templates')),
	trim_blocks=True,
	lstrip_blocks=True,
	undefined=StrictUndefined,
)

from datetime import date

SECTIONS = ['header', 'approved_tools', 'data_handling', 'meetings', 'incident_reporting', 'review']

def render_policy(profile):
	parts = []
	for name in SECTIONS:
		template = env.get_template(name + '.md.j2')
		parts.append(template.render(**profile, today=date.today().isoformat()))
	return '\n'.join(parts)

text = render_policy(profile)

out_dir = ROOT / 'output'
out_dir.mkdir(exist_ok=True)
(out_dir / 'policy.md').write_text(text)
print('Wrote', out_dir / 'policy.md')
