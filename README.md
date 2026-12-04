## 🚀 Live Dashboard

**Explore the project here:** [Personal Expense Analytics Dashboard](https://personal-expenses-analytics-ydgoeddjungpnzkquqqrpf.streamlit.app/)
# Personal Expense Analytics

## Project Overview
Personal Expense Analytics is a Python-based data analytics project that analyzes expense transactions and identifies spending patterns through interactive visualizations and a Streamlit dashboard.

The project demonstrates data cleaning, exploratory data analysis, financial insights, and report generation.

## Project Highlights
- Processed and analyzed 500 synthetic expense transactions.
- Identified monthly and category-wise spending patterns.
- Developed six visualizations to understand financial trends.
- Built an interactive dashboard using Streamlit and Plotly.
- Generated downloadable CSV files and an automated PDF report.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- ReportLab
- VS Code

## Key Features
- Expense data cleaning and preprocessing
- Overall expense analysis
- Monthly spending analysis
- Category-wise spending analysis
- Payment method analysis
- Six data visualizations
- Interactive Streamlit dashboard
- Monthly and category filters
- Downloadable CSV reports
- Automated PDF analytical report

## Project Structure
```text
Personal expenses analytics/
├── datasets/
│   ├── raw/
│   └── processed/
├── src/
├── sql/
├── dashboard/
│   └── app.py
├── reports/
├── visualizations/
├── requirements.txt
└── README.md
```

## How to Run

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run data cleaning
```bash
python src/clean_data.py
```

### 4. Run data analysis
```bash
python src/analyze_data.py
```

### 5. Launch the dashboard
```bash
python -m streamlit run dashboard/app.py
```

### 6. Generate the PDF report
```bash
python src/generate_report.py
```

## Dashboard Preview

The interactive dashboard provides:
- Financial summary metrics
- Monthly expense trends
- Category-wise spending
- Payment method distribution
- Daily spending patterns
- Filterable transaction records

## Visualizations
All generated charts are available in the `visualizations/` folder.

## Dataset
This project uses 500 synthetic expense transactions for demonstration and learning purposes. It does not contain real personal banking data.

## Project Outcome
The project transforms raw expense records into meaningful financial insights using Python analytics, interactive dashboards, and automated reporting.
