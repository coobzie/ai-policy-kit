from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from datetime import date

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ['header', 'approved_tools', 'data_handling', 'regulatory', 'meetings', 'ai_decisions', 'incident_reporting', 'review']

def load_profile(path):
    with open(path) as f:
        return yaml.safe_load(f)

def render_policy(profile):
    env = Environment(
        loader=FileSystemLoader(str(ROOT / 'templates')),
        trim_blocks=True,
        lstrip_blocks=True,
        undefined=StrictUndefined,
    )
    parts = []
    for name in SECTIONS:
        template = env.get_template(name + '.md.j2')
        parts.append(template.render(**profile, today=date.today().isoformat()))
    return '\n'.join(parts)
    
