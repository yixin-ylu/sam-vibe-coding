# Plug-in modules for existing courses

The full SAM course has six building blocks (about two weeks each), but each piece also works on its own. Below are drop-in modules
that other GWSB courses can adopt **without** turning into a programming course.
Every module runs in Google Colab with no installation and uses the same case, Smiley's $60,000 EdTech launch campaign (`data/README.md`), so instructors can mix modules freely.

| Module | Length | Fits GWSB courses like… | Notebooks | Students leave with |
|---|---|---|---|---|
| **A. Vibe-coding taster** | 1 session (75 min) | ISTM 3119 Introduction to Programming; ISTM 6200 Programming and Coding Agents; MBAD 6224 Decision Making and Data Analysis | 02 | A tested KPI script built from a prompt |
| **B. Crisis & social listening lab** | 2 sessions | MKTG 4154 Digital Marketing; MKTG 4158/6258 AI Applications in Marketing; MKTG 6290 Social Media & Influencer Marketing | 01, 05, 06 | Incident brief on the week-7 privacy rumor |
| **C. Campaign dashboard sprint** | 2 weeks | MKTG 4162/6262 Digital Marketing Analytics; DNSC 6323 Visualization for Analytics; ISTM 4209 Foundations of Web Analytics | 01–03 | A deployed dashboard + unit-economics analysis |
| **D. Automate the boring report** | 1 week | BADM 3601 Operations Management; DNSC 6271 Agile Project Management; ISTM 4213 Foundations of Cloud Applications | 04 | A scheduled pacing report with alerts |
| **E. AI agent for strategy** | 1–2 sessions | BADM 4801 Strategy Formulation and Implementation; SMPP 6204 Strategy Concepts; ISTM 6290 Generative AI with Business Applications | 07 | An audited AI-written budget memo |
| **F. Experimentation & marketing statistics** | 1 session | MKTG 3143/6243 Marketing Research; DNSC 6312 Statistics for Analytics I | 07 + `ab_test.csv` | A/B verdict with z-tests, power analysis, compliance risk |
| **G. Build-a-startup MVP** | 3–4 weeks | ISTM 4210 Information Systems Capstone; DNSC 4289 Capstone in Business Analytics; ISTM 6224 Management of Technology and Innovation | 01–07 | MVP + pricing / go-to-market slide |

Course numbers are from the GW Fall 2026 schedule (BADM, DNSC, ISTM, MKTG, MBAD, SMPP).

## Beyond social media: the same recipe, other domains

The SAM recipe is **domain + public data/API + dashboard + automation + AI layer**. Swap the domain:

| Course area | Project idea | Data / API (free) | AI layer |
|---|---|---|---|
| Finance | Personal portfolio tracker with risk alerts | Yahoo Finance (`yfinance`), FRED | LLM summary of earnings news |
| HR / People Analytics | Job-posting skills radar | USAJobs API, public job boards | Extract skills from postings into JSON |
| Supply chain | Port and shipping delay monitor | NOAA weather, public port data | Agent drafts supplier risk memo |
| Real estate | Neighborhood price explorer | Census ACS, Zillow research data | Natural-language Q&A over the data |
| Public policy / nonprofit | Grant opportunity finder | Grants.gov API | Classify fit with the org's mission |
| Accounting | Expense anomaly detector | Synthetic ledger (generated) | Explain flagged anomalies in plain English |

## Suggested sequencing for a department

1. **Semester 1:** Module A in ISTM 3119, Module B in one marketing section (pilot).
2. **Semester 2:** Full SAM course as an elective (undergraduate) + Module E in the MBA strategy capstone.
3. **Semester 3:** Graduate track. Faculty from other departments adapt the "beyond social media" recipes.
