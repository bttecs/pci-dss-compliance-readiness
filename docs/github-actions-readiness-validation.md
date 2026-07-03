# Optional GitHub Actions Workflow

The GitHub CLI token used to create this repository did not include the `workflow` scope, so the live workflow file was not pushed automatically.

If you want CI validation, copy the YAML below into `.github/workflows/readiness-validation.yml` after authenticating GitHub CLI with the `workflow` scope.

```yaml
name: PCI-DSS Readiness Validation

on:
  push:
  pull_request:

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - name: Validate readiness matrix
        run: python scripts/validate_readiness.py readiness-matrix.json
```
