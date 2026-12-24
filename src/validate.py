MISSING = object()
ALLOWED_FRAMEWORKS = ('hipaa', 'pci_dss')

REQUIRED_FIELDS = {
	'company.name': str,
	'company.size': int,
	'company.industry': str,
	'data.handles_customer_data': bool,
	'data.handles_health_data': bool,
	'data.handles_source_code': bool,
	'data.upload_documents_to_ai': bool,
	'tools.approved': list,
	'tools.personal_accounts_allowed': bool,
	'tools.ai_notetakers': bool,
	'decisions.ai_used_in_hiring': bool,
	'decisions.ai_used_in_customer_decisions': bool,
	'governance.policy_owner': str,
	'governance.incident_contact': str,
	'governance.incident_report_hours': int,
	'governance.review_months': int,
	'compliance.frameworks': list,
}

TYPE_NAMES = {str: 'text', int: 'a whole number', bool: 'true or false', list: 'a list'}

def get_value(profile, dotted):
	current = profile
	for key in dotted.split('.'):
		if not isinstance(current, dict) or key not in current:
			return MISSING
		current = current[key]
	return current


def validate_profile(profile):
	errors = []
	if not isinstance(profile, dict):
		return ['The profile file is empty or is not written as a key: value pairs.']
	for field, expected in REQUIRED_FIELDS.items():
		value = get_value(profile, field)
		if value is MISSING:
			errors.append(field + ' is missing.')
			continue
		if expected is int:
			ok = isinstance(value, int) and not isinstance(value, bool)
		else:
			ok = isinstance(value, expected)
		if not ok:
			errors.append(field + ' must be ' + TYPE_NAMES[expected] + '.')

	approved = get_value(profile, 'tools.approved')
	if isinstance(approved, list):
		if len(approved) == 0:
			errors.append('tools.approved must list at least one tool.')
		for item in approved:
			if not isinstance(item, str) or not item.strip():
				errors.append('tools.approved must contain only tool names written as text.')
				break

	for field in ('governance.review_months', 'governance.incident_report_hours'):
		value = get_value(profile, field)
		if isinstance(value, int) and not isinstance(value, bool) and value < 1:
			errors.append(field + ' must be 1 or greater.')

	for field, expected in REQUIRED_FIELDS.items():
		if expected is str:
			value = get_value(profile, field)
			if isinstance(value, str) and not value.strip():
				errors.append(field + ' must not be blank.')
				
	frameworks = get_value(profile, 'compliance.frameworks')
	if isinstance(frameworks, list):
		for f in frameworks:
			if f not in ALLOWED_FRAMEWORKS:
				errors.append('compliance.frameworks contains an unknown value: ' + str(f) + '. Allowed values: ' + ', '.join(ALLOWED_FRAMEWORKS) + '.')
			
	return errors


