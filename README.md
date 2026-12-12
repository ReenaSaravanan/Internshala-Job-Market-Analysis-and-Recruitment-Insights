<<<<<<< HEAD
<<<<<<< HEAD
# Internshala Job Market Analysis and Recruitment Insights Dashboard

An end-to-end Python/Pandas data analytics project and interactive web dashboard analyzing **5,805 valid job listings** from `datset/job1...csv` (5,806 raw rows, 1 empty trailing row removed) to help students, freshers, and job seekers understand recruitment trends, compensation ranges, experience requirements, remote opportunities, and hiring activity.

---

## Project Structure

```text
d:\data analyticsibm\
├── app.py                     # Root launcher delegating to backend.app
├── requirements.txt           # Python dependencies (Flask, Pandas, NumPy, Matplotlib, Seaborn)
├── backend/
│   ├── __init__.py
│   ├── app.py                 # Flask application factory & CLI runner
│   ├── config.py              # Central Config paths, limits & server defaults
│   ├── data_loader.py         # DatasetStore cache, schema checks & filter options
│   ├── data_cleaning.py       # Cleaning & standardization wrappers
│   ├── data_analysis.py       # Query validation, filtering, KPIs, pagination & CSV export
│   ├── visualization.py       # Dynamic chart payloads & Phase 4 static chart indexing
│   ├── routes.py              # Flask Blueprints (/api/*, /), JSON error handlers
│   └── requirements.txt       # Backend dependencies
├── datset/
│   └── job1...csv             # Source Internshala job dataset (5,806 raw rows)
├── docs/
│   ├── PROJECT_ROADMAP.md     # Phase 1 objectives, scope, milestones, timeline & QA plan
│   ├── BUSINESS_REQUIREMENTS.md # Milestone 1 Business Requirements Document (BRD)
│   ├── BUSINESS_OVERVIEW.md   # Business context, objectives & expected value
│   ├── BUSINESS_PROBLEM_STATEMENT.md # Problem definition and success criteria
│   ├── BUSINESS_QUESTIONS.md  # Business questions mapped to source fields
│   ├── PROJECT_SCOPE.md       # In-scope/out-of-scope work and assumptions
│   ├── FUNCTIONAL_REQUIREMENTS.md # Dashboard and system behavior
│   ├── DATA_CONNECTIVITY.md   # CSV, backend/API, frontend connectivity
│   ├── DATA_FLOW.md           # Ingestion-to-dashboard/report data flow
│   ├── SYSTEM_ARCHITECTURE.md # Components, interfaces & workflow
│   ├── PROJECT_FOLDER_STRUCTURE.md # File/folder inventory and purpose
│   └── FUNCTION_LEVEL_DOCUMENTATION.md # Python function catalog
├── src/
│   ├── data_pipeline.py       # ETL cleaning, regex parsing, outlier/duplicate tagging
│   ├── eda_analysis.py        # Pandas statistical summaries & markdown insight report
│   ├── phase3_analysis.py     # Data-quality audit, EDA, correlation & initial charts
│   ├── phase4_visualizations.py # Phase 4 Matplotlib & Seaborn visualization suite
│   └── business_reports.py    # Eight evidence-based business reports and charts
├── outputs/
│   ├── cleaned_jobs.csv       # Cleaned & enriched dataset (5,805 rows)
│   ├── cleaned_jobs_dedup.csv # Deduplicated dataset (5,582 rows)
│   ├── dashboard_data.json    # Structured records & metadata
│   ├── eda_summary.json       # Aggregated KPI & chart statistics
│   ├── eda_report.md          # Human-readable EDA findings report
│   ├── data_quality_report.md # Raw schema, missingness, consistency & outlier checks
│   ├── phase3_analysis_report.md
│   ├── phase4_visualization_report.md
│   ├── business_reports/      # Eight business reports and their visualizations
│   └── charts/phase4/*.png    # 8 Phase 4 Matplotlib/Seaborn visualizations
├── dashboard/
│   ├── index.html             # Responsive web dashboard UI
│   ├── styles.css             # Light/dark theme styling
│   └── app.js                 # Cross-filtering engine, SVG charts, tooltips & CSV export
└── tests/
    ├── test_pipeline.py       # ETL, EDA, Phase 3 & Phase 4 validation tests
    ├── test_backend_api.py    # Flask API, filtering, export & error handler tests
    └── test_business_reports.py # Business report content and chart checks
```

---

## Key Dataset Findings (From Actual CSV)

- **Scale:** 5,805 valid listings (5,582 after flagging 223 exact duplicates) across **2,159 unique job titles**, **3,540 companies**, and **203 unique locations**.
- **Fresher Accessibility:** **78.38%** (4,550 listings) require **0 years minimum experience** (`0-2 years`: 3,559; `0-5 years`: 898; `0-1 years`: 92; `0-3 years`: 1).
- **Salary Distribution:**
  - **5,176** numeric salary listings (`Range` or `Fixed` LPA) have a **median midpoint salary of ₹2.95 LPA** (IQR: ₹2.30–₹3.90 LPA).
  - **42** extreme salary listings (>20 LPA, up to ₹75.6 LPA midpoint) are flagged (`is_salary_outlier`) so they can be toggled cleanly; excluding them gives a clean mean of **₹3.37 LPA** (vs. ₹3.63 LPA raw mean).
  - **629** listings (10.84%) specify `"Competitive salary"` without numbers.
- **Top Career Domains:** Sales & Business Development (1,892 / 32.59%), Software & IT (866 / 14.92%), Marketing & Digital Growth (573 / 9.87%), Operations & Customer Support (528), and Design & Creative (482).
- **Locations & Remote Work:** Mumbai (766), Bangalore (749), and **Work from home** (703 / 12.11%) lead demand, followed by Delhi (595), Gurgaon (419), and Noida (330).
- **Missing Data Transparency:** `actively_hiring` is `1` (`Yes`) in 1,573 rows, `0` (`No`) in 10 rows, and `NaN` (`Unspecified`) in 4,222 rows (72.7%). `location` is missing in 1 row (row 1595). Missing values are preserved transparently rather than fabricated.

---

## Technical Documentation

- [Functional Requirements](docs/FUNCTIONAL_REQUIREMENTS.md)
- [Data Connectivity](docs/DATA_CONNECTIVITY.md)
- [Data Flow](docs/DATA_FLOW.md)
- [System Architecture](docs/SYSTEM_ARCHITECTURE.md)
- [Project Folder Structure](docs/PROJECT_FOLDER_STRUCTURE.md)
- [Function-Level Documentation](docs/FUNCTION_LEVEL_DOCUMENTATION.md)

## Business Reports

Generate or refresh the eight reports and their charts with:

```powershell
python -m src.business_reports
```

The generated Markdown reports are in `outputs/business_reports/`; charts are in
`outputs/business_reports/charts/`. Each report includes its business question,
method, relevant columns, visualization, findings, interpretation, recommendations,
and scope limitations.

- [Job Market Overview](outputs/business_reports/01_job_market_overview_report.md)
- [Job Role Distribution](outputs/business_reports/02_job_role_distribution_report.md)
- [Company-wise Recruitment](outputs/business_reports/03_company_wise_recruitment_report.md)
- [Salary and Compensation](outputs/business_reports/04_salary_and_compensation_report.md)
- [Experience Requirements](outputs/business_reports/05_experience_requirements_report.md)
- [Location-wise Opportunities](outputs/business_reports/06_location_wise_job_opportunities_report.md)
- [Active Hiring Analysis](outputs/business_reports/07_active_hiring_analysis_report.md)
- [Insights and Recommendations](outputs/business_reports/08_job_market_insights_and_recommendations_report.md)

## How to Run

1. **Run the Data Processing, EDA & Quality Reports:**
   ```powershell
   python src/data_pipeline.py
   python src/eda_analysis.py
   python -m src.phase3_analysis
   python -m src.business_reports
   ```

   The cleaned CSV preserves all valid listings and includes `min_lpa`, `max_lpa`,
   `mid_lpa` and `average_lpa` (the arithmetic salary-range midpoint), plus parsed
   experience bounds. The quality report and EDA outputs are written under `outputs/`.

2. **Run the Automated Validation Tests:**
   ```powershell
   python -m unittest discover -s tests -v
   ```

3. **Launch the Interactive Web Dashboard (Flask Backend):**
   ```powershell
   python -m backend.app --host 127.0.0.1 --port 8050
   # or: python app.py --host 127.0.0.1 --port 8050
   ```
   Then open `http://127.0.0.1:8050` in your browser.

   The dashboard includes six responsive analysis sections: Executive Overview,
   Job Market, Salary & Compensation, Experience, Company Recruitment, and
   Location & Employment. Charts and KPIs load from the Flask API and the cleaned
   CSV; no sample chart data is embedded in the frontend.

   **Available Backend API Endpoints:**
   - `GET /api/health` — Backend status & loaded row count
   - `GET /api/filters` — Dropdown filter options
   - `GET /api/dashboard-data` — Full dashboard metadata, EDA summary & records
   - `GET /api/kpis` — Filtered KPI calculations
   - `GET /api/charts` — Filtered chart datasets & Phase 4 static chart links
   - `GET /api/jobs` — Server-side filtered, sorted, paginated listings
   - `GET /api/export` — Downloadable CSV of filtered listings
   - `GET /api/charts/static/<filename>` — Generated Matplotlib/Seaborn PNG charts
=======
# Internshala_jobs_dataAnalytics
This repository give insights about internshala jobs dataset
>>>>>>> origin/main
=======
# Internshala-Job-Market-Analysis-and-Recruitment-Insights
>>>>>>> origin/main
