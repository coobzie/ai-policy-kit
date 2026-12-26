import argparse
from pathlib import Path
from render import load_profile, render_policy
import sys
import yaml
from validate import validate_profile
from discover import load_services, read_domains, find_services, split_by_approval, approved_but_unseen

def main():
	parser = argparse.ArgumentParser(description='Generate an AI acceptable use policy draft from a company profile.')
	parser.add_argument('--profile', required=True, help='path to the YAML profile')
	parser.add_argument('--out', default='policy.md', help='where to write the policy')
	parser.add_argument('--domains', help='optional text file of domains seen on the network, one per line')
	args = parser.parse_args()

	try:
		profile = load_profile(args.profile)
	except FileNotFoundError:
		print('Error: could not find the profile file', args.profile)
		sys.exit(1)
	except yaml.YAMLError:
		print('Error: the profile file is not valid YAML. Check the indentation and colons.')
		sys.exit(1)

	errors = validate_profile(profile)
	if errors:
		print('The profile has problems:')
		for e in errors:
			print(' -', e)
		sys.exit(1)

	if args.domains:
		found = find_services(read_domains(args.domains), load_services())
		ok, shadow = split_by_approval(found, profile['tools']['approved'])
		print('Approved AI services seen on the network:')
		for name in sorted(ok):
			print(' -', name, '(' + ', '.join(sorted(ok[name])) + ')')
		print('AI services seen but NOT on the approved list:')
		for name in sorted(shadow):
			print(' -', name, '(' + ', '.join(sorted(shadow[name])) + ')')
		missing = approved_but_unseen(found, profile['tools']['approved'])
		print('Approved tools not seen on the network:')
		for tool in missing:
			print(' -', tool)
		if not missing:
			print(' - none')
		print('Note: not seen does not prove a tool is unused. It may be used from other networks or devices.')
		print()

	text = render_policy(profile)
	Path(args.out).parent.mkdir(parents=True, exist_ok=True)
	Path(args.out).write_text(text)
	print('Wrote', args.out)

if __name__ == '__main__':
	main()
