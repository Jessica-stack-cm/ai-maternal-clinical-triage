# AI Maternal Clinical Risk Triage (Queue-Priority Prototype)

Queue-priority prototype only. Never clears a patient to go home.

- **Author:** Jessica Oboh-Kalu (`Jessica-stack-cm`)
- **Focus:** Computer Science & AI — Health Informatics & Clinical Decision Support
- **Live Interactive Demo:** [Launch Maternal Triage Queue App](https://ai-maternal-clinical-triage-fzwhqeahanuadazj3qpqzz.streamlit.app/)

## 1. Clinical Motivation
Inspired by 22 months of frontline maternal outreach and vital-signs triage observation at Eredo Primary Health Care (Lagos, Nigeria), where handwritten registers make urgent cases easy to miss in a busy queue.

## 2. Data Audit (`Maternal Health Risk Data Set.csv`)
- **Raw table:** `1,014` rows, `7` columns, `0` missing values.
- **Deduplication:** `562` exact duplicate rows removed -> `452` unique rows (prevents train/test split leakage).
- **Conflicting labels:** `35` identical vital-sign combinations carry different `RiskLevel` labels, showing 6 vitals alone miss clinical context (gestational age, symptoms, proteinuria).
- **Unit & range checks:** `BodyTemp` is Fahrenheit (`°F`), `BS` is `mmol/L`, and impossible `HeartRate < 40` entries (min `7` bpm) were filtered out.

## 3. 5-Fold Cross-Validation (`high risk` vs. rest, `112` unique cases)
- **`0.50` threshold:** caught `80/112` (`recall = 0.71`, `precision = 0.78`, `23` false alarms)
- **`0.35` chosen point:** caught `85/112` (`recall = 0.76`, `precision = 0.73`, `31` false alarms)
- **`0.25` threshold:** caught `90/112` (`recall = 0.80`, `precision = 0.64`, `50` false alarms)

## 4. Error Analysis & Hybrid Safety Fix
Random Forest alone scored an extreme glucose case (`BS = 18.0` mmol/L, `BP = 130/80`) at `0.07`. `app.py` pairs the `0.35` operating threshold with hard clinical safety rules (`BP >= 140/90` mmHg or `BS >= 11.1` mmol/L) so extreme readings always trigger escalation.
