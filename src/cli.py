import argparse
from pathlib import Path
from render import load_profile, render_policy


def main():
	parser = argparse.ArgumentParser(description='Generate an AI acceptable use policy draft from a company profile.')
	parser.add_argument('--profile', required=True, help='path to the YAML profile')
	parser.add_argument('--out', default='policy.md', help='where to write the policy')
	args = parser.parse_args()

	profile = load_profile(args.profile)
	text = render_policy(profile)
	Path(args.out).parent.mkdir(parents=True, exist_ok=True)
	Path(args.out).write_text(text)
	print('Wrote', args.out)

if __name__ == '__main__':
	main()
