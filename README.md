# ipt2-gradecalc

A small grade calculator for IT 316 – Integrative Programming and Technologies 2.
It computes a final grade (30% prelim, 30% midterm, 40% finals) and a PASSED/FAILED remark.

[![CI](https://github.com/dagohoystephaniegyle-lab/ipt2-gradecalc/actions/workflows/ci.yml/badge.svg)](https://github.com/dagohoystephaniegyle-lab/ipt2-gradecalc/actions/workflows/ci.yml)

## Team

Team description: We are Stephanie and Andrea, working together to develop the ipt2-gradecalc project for IT 316.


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
