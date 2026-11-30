# Security policy

This repository contains benchmark scripts and tooling; it ships no service. Relevant issues include scripts that
download or execute remote content (`scripts/fetch_data.sh`, `scripts/setup_movetk.sh`, which pin and verify what they
fetch), unsafe handling of file paths, and leaked credentials or personal data in the tree.

To report a vulnerability, please do not open a public issue. Use GitHub's private vulnerability reporting
("Report a vulnerability" under the repository's Security tab), or e-mail TODO: add contact e-mail.
(Maintainer TODO: the advisory link works only once "Private vulnerability reporting" is enabled in the repository settings.)
Include the affected file, how to reproduce, and the commit you tested. There is no service-level commitment; reports
are handled on a best-effort basis by the maintainer.

Only the latest commit on `main` is supported. Vulnerabilities in the compared libraries or datasets should be
reported to their own projects.
