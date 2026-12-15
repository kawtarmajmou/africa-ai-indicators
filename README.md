# Africa AI Indicators

A 20-indicator framework for comparing **connectivity, AI readiness, work exposure, research output and responsible-AI governance** across African countries.

This project grows out of my role as AI and Digital Data Analyst (Officer) with The Digital Palaver at YouthShare Initiatives, where I selected 20 indicators from five public sources: ITU, the IMF AI Preparedness Index, the ILO generative AI exposure index, OpenAlex, and the Global Index on Responsible AI.

## Why this framework

AI policy discussions often use one headline ranking. That hides the real story: a country can have strong mobile connectivity but weak data protection, or growing research output but low affordability. This framework keeps five families separate so gaps stay visible:

| Family | Question it answers |
|---|---|
| Connectivity | Can people actually get online, and can they afford it? |
| AI readiness | Are infrastructure, skills and innovation ecosystems ready? |
| Uses and work | Which jobs may be augmented or automated by generative AI? |
| Research | Is the country producing AI knowledge, and with whom? |
| Governance | Are responsible-AI institutions and laws in place? |

## What is in this repository

```text
data/indicator_dictionary.csv   The 20 indicators: source, unit, reason for selection
data/country_values_template.csv Empty template for country values (no invented data)
src/validate_indicators.py      Checks the dictionary and template for completeness
docs/methodology.md             Selection rules, coverage rules and limitations
```

## Data honesty rules

- Country values are filled only from the named source download, with the year recorded.
- If a source does not cover a country, the cell stays **not covered**. No substitute index, no estimate.
- Regional figures are never presented as country figures.
- Licences are checked per source before any figure is published.

## How to run

```bash
python3 src/validate_indicators.py
```

## Author

Kawtar Majmou — B.Eng. Software Engineering, Sichuan University
GitHub: https://github.com/kawtarmajmou
LinkedIn: https://www.linkedin.com/in/kawtar-majmou-064786204/
YouthShare profile: https://youthshareinitiatives.org/fr/personnes/kawtar-majmou
