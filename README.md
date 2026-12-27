# AI Policy Kit

This tool generates a sample AI acceptable use policy for a business. It is meant for small companies that have no compliance or AI professionals on staff. The generated policy covers approved tools, data handling, AI meeting tools, incident reporting, policy review, regulatory requirements and decisions that affect people.

> **Important:** The output is a draft and is not legal advice. Review it against local law, industry requirements, and your own situation before adopting it.

**Status:** v0.4. Tested with Python 3.13.

## Try it in your browser

**https://coobzie.github.io/ai-policy-kit/web/**

No install, account, or CLI. Fill in the form, download a draft policy, and optionally upload a list of domains to see which AI tools your network has been reaching. Your answers and uploaded files are processed in your browser and are not sent to me. The page does load its code libraries from a public CDN.

## Quick start

```bash
git clone https://github.com/coobzie/ai-policy-kit.git
cd ai-policy-kit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/cli.py --profile profiles/example-small-company.yaml --out my-policy.md
```

This generates a policy for a made-up company. See the [example policy](examples/example-co-policy.md) for what the output looks like.

## Web form

If you would rather not edit a YAML file, use the web form. It will ask all the same questions in a more user friendly UI and produce the same policy for review with an option to download.

```bash
pip install -r requirements-ui.txt
streamlit run src/ui.py --server.address localhost
```

Open the address it prints (usually http://localhost:8501) in your browser, fill out the form, and click **Generate policy**.

**Discovery.** You can also upload a txt file of domains, one per line, to see which AI services appear on your network. The report shows already approved and seen, unseen, and not approved domains.

**Privacy.** The form runs on your own computer. It does not save answers or uploaded files.

>** Do not host this form publicly with real company data.** A hosted copy would send your answers and domain lists to a server. That is outside the privacy promise of this tool.

The command-line version still works for those who prefer, or want to automate it. See the quick start above!

## Make it your own

The tool reads your answers from a profile file, which is a short YAML questionnaire.

1. Copy `profiles/example-small-company.yaml` to a new file, such as `my-profile.yaml`.
2. Edit the answers to match your company.
3. Run the tool on your copy:

```bash
python src/cli.py --profile my-profile.yaml --out my-policy.md
```

If a field is missing or has the wrong type, the tool lists every problem in plain language and does not produce a policy.

## The profile file

Each question changes the generated policy.

| Field | Type | What it changes |
|---|---|---|
| company.name | text | Company name in the policy header |
| company.industry | text | Printed in the policy header |
| compliance.frameworks | text | Adds framework-specific requirements. Allowed values: hipaa, pci_dss |
| data.handles_customer_data | true/false | Adds a rule against entering customer information into unapproved AI tools |
| data.handles_health_data | true/false | Adds stricter handling rules for health information, and extra review in meeting and incident sections |
| data.handles_source_code | true/false | Adds a rule about intellectual property and review of AI-generated code |
| data.upload_documents_to_ai | true/false | Allows document uploads to approved tools only if the documents contain no restricted information, or prohibits uploads |
| tools.approved | list | Fills the approved tools section |
| tools.personal_accounts_allowed | true/false | Allows or prohibits personal AI accounts |
| tools.ai_notetakers | true/false | Sets rules for AI meeting tools, or prohibits them |
| decisions.ai_used_in_hiring | true/false | Adds human review, bias review, and notice requirements for hiring decisions |
| decisions.ai_used_in_customer_decisions | true/false | Adds human review and a way for customers to ask for a person to review the outcome |
| governance.policy_owner | text | Names the person who approves exceptions and owns the policy |
| governance.incident_contact | text | Names who employees report incidents to |
| governance.incident_report_hours | number | Sets how quickly incidents must be reported |
| governance.review_months | number | Sets how often the policy is reviewed |

## Discovery

The tool can also look for AI services a company is already using as well as approved tools not seen on the network. Give it a plain text file of domains seen on the network, one domain per line. Lines starting with `#` are ignored.

```bash
python src/cli.py --profile my-profile.yaml --domains my-domains.txt --out my-policy.md
```

To try it, use the sample file: `--domains tests/sample-domains.txt`.

The report lists AI services that are approved in your profile, and AI services that were seen but are not on the approved list (shadow AI).

**Privacy.** Discovery takes company-level domain lists only. It never ties a domain to a person, and it does not store the list. Pass aggregated lists, not logs that identify individual users.

**Matching rule.** A domain matches a known AI service only if it is identical to a known domain or a true subdomain of it. Lookalikes such as `notchatgpt.com` or `chatgpt.com.evil.example` are not matched.

## Limitations

- The list of known AI services is short and needs ongoing maintenance.
- Approved-tool matching is by name, so `ChatGPT` matches `ChatGPT Team`. Unusual tool names may be matched incorrectly.
- Discovery sees domain names only. It does not detect AI features built into other apps, or use on personal devices outside the network.
- The templates are general. They do not address rules specific to a country, state, or industry, and they have not been reviewed by a lawyer (see the notice at the top).
- v0.1 is clone-and-run. It cannot yet be installed with pip.
- Framework clauses are general and not legal advice.
- Discovery cannot search a path, this can be a problem when AI tools can be accessed via a general website like Grok via X.
## Contributing

- Add services to `data/ai_services.yaml`.
- Add or improve templates in `templates/`.
- Install pytest with `pip install pytest`, then run `pytest` before opening a pull request.

## License

Code: MIT License (see `LICENSE`).

Policy templates in `templates/`: CC BY 4.0. You may reuse and adapt the wording with attribution.
