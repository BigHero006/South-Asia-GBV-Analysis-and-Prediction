# Gender-Based Violence (GBV) in South Asia - Analysis & Dashboard

A comprehensive data analysis and interactive dashboard for understanding Gender-Based Violence patterns across South Asia (2019-2025). This project includes both a Jupyter Notebook for exploratory analysis and a Streamlit web application for interactive visualization with real-time filtering.

---

## 📋 Project Overview

This project analyzes GBV incidents across 8 South Asian countries:
- **India**, **Pakistan**, **Bangladesh**, **Nepal**, **Sri Lanka**, **Afghanistan**, **Maldives**, **Bhutan**

### Key Analysis Areas:
- **Incident Trends**: Year-over-year GBV case reporting patterns
- **Crime Categories**: Breakdown of GBV crime types and dominance
- **Victim Demographics**: Analysis of affected demographic groups
- **Case Resolution**: Justice system resolution rates by country
- **Geospatial Intensity**: Country-level GBV burden mapping
- **Forecasting**: Regional forecast model (2019-2027) using statistical methods
- **Contextual Factors**: Correlation with GDP, gender inequality, and literacy rates

---

## 📁 Project Structure

```
DVGRPAssignMain/
├── app.py                                      # Streamlit interactive dashboard
├── GBV_in_SouthAsia_updated 2.ipynb           # Jupyter Notebook with full analysis
├── requirements.txt                            # Python dependencies
├── README.md                                   # This file
└── Dataset/
    ├── GBV_Incidents.csv                      # Incident case records
    ├── GBV_Victims.csv                        # Victim demographic data
    ├── GBV_Justice.csv                        # Case resolution data
    └── GBV_Context.csv                        # Socio-economic context
```

---

## 🚀 Quick Start

### 1. **Prerequisites**
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### 2. **Installation**

#### Step 1: Clone/Navigate to Project
```bash
cd (source)
```

#### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- **streamlit** - Web app framework
- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **matplotlib** - Static visualization
- **seaborn** - Statistical visualization
- **scipy** - Statistical analysis (outlier detection)
- **plotly** - Interactive charts (geospatial)
- **squarify** - Treemap visualization
- **statsmodels** - Time series forecasting

---

## 📊 Running the Project

### **Option A: Streamlit Dashboard (Recommended for Visualization)**

The Streamlit app provides an **interactive, filtered dashboard** with real-time data updates.

#### Start the App:
```bash
streamlit run app.py
```

#### Expected Output:
```
  You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501
```

#### Open in Browser:
Navigate to `http://localhost:8501`

#### Dashboard Features:
- **Left Sidebar Filters**:
  - Year Range slider (2019-2025)
  - Region selector
  - Country selector
  
- **KPI Cards** (top of page):
  - Average Cases
  - Total Cases Reported
  - Top Crime Category
  - Most Affected Country

- **Visualizations** (6 charts):
  1. **Total GBV Cases by Country** - Horizontal bar chart
  2. **Annual Trend by Country** - Time series with India + others breakdown
  3. **Crime Category Dominance** - Treemap showing crime distribution
  4. **Case Resolution Rate** - Resolution % by country with regional average
  5. **Crime-Share Heatmap** - Normalized crime intensity per country
  6. **Geospatial Choropleth** - Interactive world map of GBV burden

#### Stop the App:
Press `Ctrl+C` in the terminal

---

### **Option B: Jupyter Notebook (For Detailed Analysis)**

The Jupyter Notebook contains the complete exploratory data analysis with formatted output and explanations.

#### Start Jupyter:
```bash
jupyter notebook
```

#### Or Use Jupyter Lab (Alternative):
```bash
jupyter lab
```

#### Navigate to Notebook:
- Browser opens to `http://localhost:8888`
- Click on `GBV_in_SouthAsia_updated 2.ipynb`

#### Notebook Sections:

1. **Libraries & Setup** (Cell 1-3)
   - Import all dependencies
   - Configure color palettes and styling

2. **Data Loading** (Cell 4-5)
   - Load CSV files from Dataset folder
   - Display dataset structure and samples

3. **Data Merging** (Cell 6-10)
   - Combine incidents, victims, justice, and context data
   - Validate merge integrity

4. **Data Cleaning** (Cell 11-14)
   - Handle missing values
   - Remove statistical outliers using IQR and z-score methods
   - Display data quality metrics

5. **Exploratory Data Analysis** (Cell 15)
   - Statistical summaries
   - Demographic breakdowns
   - Resolution rate by country
   - Socio-economic indicators

6. **10 Visualization Charts** (Cell 16-38)
   - Chart 1-6: Core visualizations (country totals, trends, crime categories, etc.)
   - Chart 7: Geospatial choropleth (requires Plotly)
   - Chart 8: Butterfly comparison chart (2019 vs 2025)
   - Chart 10: Regional forecast with 95% confidence bands

#### Running Cells:
- **Run single cell**: `Shift+Enter` or click ▶ button
- **Run all cells**: Cell → Run All
- **Clear outputs**: Cell → All Output → Clear

#### Stop Jupyter:
Press `Ctrl+C` in terminal, then confirm with `y`

---

## 📈 Visualizations Explained

### **Streamlit Dashboard Charts:**

| Chart | Purpose | Filtering |
|-------|---------|-----------|
| Total Cases by Country | Compare burden across nations | Year, Region, Country |
| Annual Trend | Track changes over time (2019-2025) | Year, Region, Country |
| Crime Dominance | Identify most prevalent crime types | Year, Region, Country |
| Resolution Rate | Justice system effectiveness | Year, Region, Country |
| Crime Heatmap | Crime distribution per country | Year, Region, Country |
| Geospatial Map | Visual country-level intensity | Year Range only |

### **Notebook-Only Visualizations:**

- **Butterfly Chart**: Year-end comparison showing growth/decline per country
- **Forecast Chart**: 2-year forecast (2026-2027) with 95% confidence intervals using Exponential Smoothing or linear regression

---

## 📊 KPI Formulas

The dashboard displays 4 key performance indicators calculated as follows:

### 1. **Average Cases**
$$\text{Average Cases} = \frac{\sum \text{Cases\_Reported}}{n \text{ records}}$$

### 2. **Total Cases Reported**
$$\text{Total Cases} = \sum \text{Cases\_Reported in filtered period}$$

### 3. **Top Crime Category**
$$\text{Top Crime} = \arg\max_{c} \left(\sum \text{Cases for category } c\right)$$

### 4. **Most Affected Country**
$$\text{Most Affected} = \arg\max_{k} \left(\sum \text{Cases for country } k\right)$$

---

## 🔧 Configuration & Customization

### **Filter Behavior (app.py):**
- **Default State**: Year range: 2019-2025
- **KPI Calculation**: Based on year filter only (before country/region applied)
- **Chart Updates**: Real-time when filters change

### **Output Files:**
- Charts are displayed in-app (no exports by default)
- Notebook outputs can be saved manually via cell export

### **Styling:**
- **Color Palette**: IBM colorblind-safe palette
- **Theme**: Light background with dark text
- **Font**: DejaVu Sans (matplotlib), Manrope (Streamlit)

---

## 📦 Data Dictionary

### **GBV_Incidents.csv**
- `Country`: Country name
- `Year`: Calendar year (2019-2025)
- `Region`: Geographic region (South Asia, etc.)
- `Crime_Category`: Type of GBV crime
- `Cases_Reported`: Number of reported cases

### **GBV_Victims.csv**
- `Country`, `Year`, `Crime_Category`: Identifiers
- `Victim_Demographic`: Group classification (Woman, Girl-Child, Boy-Child, Man)
- `Victim_Count`: Estimated victim count

### **GBV_Justice.csv**
- `Country`, `Year`, `Region`: Identifiers
- `Cases_Registered`: Cases formally registered with authorities
- `Cases_Resolved`: Cases resolved through justice system

### **GBV_Context.csv**
- `Country`, `Year`: Identifiers
- `GDP_Per_Capita_USD`: Economic indicator
- `Gender_Inequality_Index`: UN gender-based metric
- `Female_Literacy_Rate`: Educational indicator

---


## 📝 Requirements.txt Contents

```
streamlit>=1.33.0
pandas>=2.2.0
numpy>=1.26.0
scipy>=1.11.0
plotly>=5.22.0
matplotlib>=3.8.0
seaborn>=0.13.0
squarify>=0.4.4
statsmodels>=0.14.0
```

---

## 📂 How to Submit Assignment

Ensure the following files are included:

✅ `app.py` - Streamlit application  
✅ `GBV_in_SouthAsia_updated 2.ipynb` - Jupyter Notebook  
✅ `requirements.txt` - Project dependencies  
✅ `README.md` - This file  
✅ `Dataset/` folder - All 4 CSV files  

**To verify setup works:**
```bash
# Test 1: Check dependencies
pip install -r requirements.txt

# Test 2: Run app
streamlit run app.py

# Test 3: Run notebook
jupyter notebook
```

---

## 🎯 Key Insights from Analysis

1. **Regional Burden**: India dominates case reporting (highest absolute numbers)
2. **Crime Patterns**: Specific crime types vary by country and year
3. **Resolution Gap**: Significant variation in justice system efficiency across countries
4. **Demographic Impact**: Children and women are disproportionately affected
5. **Trend**: Forecast model predicts trajectory through 2027 with confidence intervals

---

## 👤 Author & Contact

**Project**: Gender-Based Violence Analysis & Dashboard  
**Dataset**: GBV in South Asia (2019-2025)  
**Tools**: Jupyter, Streamlit, Pandas, Matplotlib, Plotly

---

## 📄 License & Attribution

This project uses publicly available anonymized GBV data for educational and research purposes.

---

## ✨ Features Summary

✅ Real-time interactive filtering  
✅ 6+ publication-ready visualizations  
✅ Statistical outlier detection  
✅ Time series forecasting  
✅ Geospatial choropleth mapping  
✅ KPI dashboard with dynamic calculations  
✅ Color-blind accessible palette  
✅ Complete data preprocessing pipeline  


