MISSING = object()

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
	return errors


