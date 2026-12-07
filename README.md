# RetailPulse – Retail Sales Analytics Dashboard

An interactive retail sales analytics dashboard built using Python, Pandas, SQLite, SQL, Streamlit and Plotly.

## 🚀 Live Dashboard

**Explore the deployed application:**
https://retailpulse-sales-analytics-y9pn4qjrxgmazj4yhzgyos.streamlit.app/


## 📸 Dashboard Preview

### 1. Dashboard Overview
![Dashboard Overview](screenshots/dashboard_overview.png)

### 2. Sales Trends
![Sales Trends](screenshots/sales_trends.png)

### 3. Business Analysis
![Business Analysis](screenshots/business_analysis.png)

### 4. Detailed Sales Records
![Detailed Sales Records](screenshots/detailed_records.png)


## 📌 Project Overview

RetailPulse is a retail business intelligence project designed to analyze sales performance, revenue, profitability, product performance and regional business trends.

It transforms raw retail sales data into meaningful business insights through an interactive dashboard.

## ✨ Key Features

- Interactive dashboard with a professional dark theme
- KPI cards for Total Revenue, Total Profit, Total Orders and Profit Margin
- Date-range filtering
- Product category and region filters
- Monthly revenue trend visualization
- Category-wise revenue analysis
- Region-wise profit analysis
- Top 5 best-selling products
- Business insights based on sales performance
- Detailed sales records

## 🛠️ Technology Stack

- **Python** – Core programming
- **Pandas** – Data cleaning and analysis
- **SQLite** – Database storage
- **SQL** – Data querying and aggregation
- **Streamlit** – Interactive dashboard
- **Plotly** – Data visualization
- **Git & GitHub** – Version control and source code hosting

## 📊 Dataset

The project uses a generated synthetic retail dataset containing 500 sales records.

The dataset includes:

- Order ID
- Order Date
- Product
- Category
- Region
- Quantity
- Price
- Cost Price
- Revenue
- Profit

**Note:** The dataset is synthetic and created for educational and portfolio demonstration purposes. It does not represent actual company sales.

## 📈 Business Metrics

| Metric | Value |
|---|---:|
| Total Revenue | ₹1,46,75,800 |
| Total Profit | ₹38,28,500 |
| Profit Margin | 26.09% |
| Total Records | 500 |

## ✅ Data Validation

A separate quality-check script (`verify.py`) validates CSV data against the SQLite database.

Validation results:

- Record count consistency: PASS
- Revenue consistency: PASS
- Profit consistency: PASS
- Missing values: 0
- Duplicate Order IDs: 0
- Invalid quantities: 0

## 📁 Project Structure

```text
RetailPulse/
│
├── data/
│   ├── sales_data.csv
│   └── cleaned_sales_data.csv
│
├── database/
│   └── retailpulse.db
│
├── dataset.py
├── analysis.py
├── database.py
├── app.py
├── verify.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AafrinBanu0212/RetailPulse-Sales-Analytics.git
```

### 2. Navigate to the project folder

```bash
cd RetailPulse-Sales-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Generate the dataset and database

```bash
python dataset.py
python analysis.py
python database.py
```

### 7. Run the dashboard

```bash
streamlit run app.py
```

## 🧪 Quality Testing

Run the validation script:

```bash
python verify.py
```

## 🎯 Project Objective

The objective of RetailPulse is to demonstrate practical skills in data cleaning, exploratory data analysis, SQL database management, business intelligence and interactive data visualization.

---

**Developed as an MSc Computer Science portfolio project.**