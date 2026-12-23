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
template = env.get_template('data_handling.md.j2')
print(template.render(**profile))
