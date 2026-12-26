from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def load_services():
	with open(ROOT / 'data' / 'ai_services.yaml') as f:
		return yaml.safe_load(f)


def parse_domains(text):
	domains = []
	for line in text.splitlines():
		line = line.strip().lower().rstrip('.')
		if line and not line.startswith('#'):
			domains.append(line)
	return domains


def read_domains(path):
	return parse_domains(Path(path).read_text())

	
def domain_matches(domain, known):
	return domain == known or domain.endswith('.' + known)

def find_services(domains, services):
	found = {}
	for service in services:
		for domain in domains:
			for known in service['domains']:
				if domain_matches(domain, known):
					found.setdefault(service['name'], set()).add(domain)
	return found



def split_by_approval(found, approved):
	approved_lower = [a.lower() for a in approved]
	ok = {}
	shadow = {}
	for name, hits in found.items():
		if any(name.lower() in a for a in approved_lower):
			ok[name] = hits
		else:
			shadow[name] = hits
	return ok, shadow

def approved_but_unseen(found, approved):
	seen_names = [name.lower() for name in found]
	missing = []
	for tool in approved:
		if not any(name in tool.lower() for name in seen_names):
			missing.append(tool)
	return missing
