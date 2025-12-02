# Interactive Data Visualization Dashboard

An interactive multi-chart analytics dashboard built using **Streamlit** and **Plotly**.  
The system enables users to upload structured data (CSV, Excel, JSON), explore it through filters, and visualize insights using multiple chart types — all within a clean, user-friendly interface.

---

## Features

### Data Upload & Handling
- Upload **CSV, Excel, or JSON** files directly from the browser.
- Automatic preprocessing:
  - Duplicate removal
  - Basic data type correction
- Data preview table for inspection.

---

## Data Overview (KPIs)
The dashboard automatically displays essential dataset statistics:
- **Total Rows**
- **Total Columns**
- **Numeric Columns Count**

---

## Visualization Modules

Multiple charts are generated simultaneously with individual configuration controls:

- **Line Chart** — Trend and time-series analysis  
- **Bar Chart** — Category-based comparison  
- **Scatter Plot** — Relationship and distribution  
- **Pie Chart** — Proportion visualization  
- **Correlation Heatmap** — Understanding variable correlations  
- **Histogram** — Numerical feature distribution  
- **Box Plot** — Outlier and spread analysis  
- **Violin Plot** — Density + distribution view  

Each chart allows:
- X / Y axis selection  
- Category selections  
- Bin size (for histograms)  
- Optional filters  

---

## Data Export
- Download the **cleaned and processed dataset** as a CSV file.

---

## Tech Stack
- **Python**
- **Streamlit** (UI)
- **Plotly** (Interactive graphs)
- **Pandas / NumPy** (Data processing)


