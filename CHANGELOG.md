# Changelog

## v0.4.0
###Added
- Browser version at https://coobzie.github.io/ai-policy-kit/web/. Runs entirely in the browser using stlite (Streamlit compiled to WebAssembly), so there is nothing to install, no server to run, and no account.
- `.nojekyll` so Github Pages serves the files exactly as they are.

###Notes
- The browser version uses the same source files as the CLI and the local web form, and produces identical output for the same answers.
- The page loads stlite and Python (Pyodide) from a public CDN on each visit. So it needs an internet connection and may be blocked on strict networks.

## v0.3.0
###Added
- Web form (Streamlit) that generates the same policy as the CLI, with download button.
- Domain list upload, with three discovery reports
###Changed
- Split parse_domains out of read_domains so the CLI and form share one parser.

## v0.2.0
### Added
- Regulatory requirements section drivern by compliance.frameworks (HIPAA, PCI DSS)
- Section for decisions that affect people (hiring, customer decisions)
- Source code clause in data handling
- Discovery report of approved tools not seen on the network
- More AI services, plus tests that check the data file format
### Changed
- Industry label is now printed in the policy header
- Removed the unused company.size field
### Fixed
- Stray line breaks in the meetings clause and editor text in a template


## v0.1.0
- Initial Release
