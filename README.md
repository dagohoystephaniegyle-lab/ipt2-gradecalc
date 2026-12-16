# ipt2-gradecalc

A small grade calculator for IT 316 – Integrative Programming and Technologies 2.
It computes a final grade (30% prelim, 30% midterm, 40% finals) and a PASSED/FAILED remark.

<!-- Activity 3: paste your CI status badge on the next line -->


## Team

Team description: We are Andrea and Stephanie, collaborating to develop the ipt2-gradecalc project using Git and GitHub.

| Role      | Name                   | GitHub username          |
|-----------|------------------------|--------------------------|
| Partner A | Stephanie Gyle Dagohoy | dagohoystephaniegyle-lab |
| Partner B | Andrea Necol Patac     | patacandrea-coder        |

## How to run the tests

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v --cov=grades --cov-report=term-missing
```
