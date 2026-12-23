import yaml

with open('profiles/example-small-company.yaml') as f:
	profile = yaml.safe_load(f)

print(profile)
print(profile['company']['name'])
print(profile['tools']['approved'])


