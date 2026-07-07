# ☕ CoffeeVision

<div align="center">

# ☕✨ CoffeeVision

### *Brewing meaningful business insights from coffee shop sales with Python.*

<img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas">
<img src="https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge">
<img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge">

*Turning raw coffee shop transactions into actionable business intelligence.* ☕📊

</div>

---

# 🌟 Overview

**CoffeeVision** is a Python-powered business/data analytics project that explores **149,000+ coffee shop transactions** to uncover sales patterns, customer purchasing behavior, product performance, and store revenue.

Using **Pandas** for data analysis and **Matplotlib** for visualization, the project transforms raw transactional data into meaningful business insights through interactive analysis, automated reporting, and professional visualizations.

---

# ✨ Features

### 📊 Sales Analytics

* 💰 Total Revenue Analysis
* 🛒 Total Transactions
* ☕ Total Coffee Sold
* 💵 Average Order Value
* 📦 Product Performance Analysis
* 🏪 Store Revenue Comparison
* 🥤 Product Category Analysis

---

# 📈 Key Business Insights

After analyzing **149,116 coffee shop transactions**, CoffeeVision uncovered several valuable business insights:

☕ **Coffee remains the primary revenue driver**, accounting for the largest share of total sales.

🏪 **Hell's Kitchen** generated the highest overall revenue among all store locations.

💰 Premium beverages such as specialty coffees contributed significantly to overall revenue despite lower sales volumes.

📦 A small group of top-performing products generated a disproportionately large percentage of total revenue, highlighting high-value menu items.

📊 Product category analysis revealed clear customer preferences, enabling better inventory planning and product placement.

📅 Daily revenue trends provide valuable insights into customer demand patterns that can support staffing and promotional decisions.

💵 The average order value helps evaluate customer spending behavior and serves as a useful KPI for future business growth.
---

### 📊 Visualizations

* ☕ Revenue by Store
* 🏪 Revenue Share (Pie Chart)
* 📈 Daily Revenue Trend
* 📦 Top Revenue Products
* 🥤 Product Categories
* 💰 Unit Price Distribution

---

### ⚙️ Automation

* 📄 Automatic Sales Report
* 💾 Clean Dataset Export
* 📁 Chart Generation
* 📊 Business Metrics Calculation

---

# 🏗️ Project Workflow

```text
                   Coffee Shop Dataset
                           │
                           ▼
                 Load Excel Dataset
                           │
                           ▼
                    Data Cleaning
                           │
                           ▼
               Revenue Calculation
                           │
                           ▼
          Sales & Business Analytics
                           │
        ┌───────────┬───────────┬───────────┐
        ▼           ▼           ▼
   Revenue     Products      Stores
   Analysis    Analysis      Analysis
        │           │           │
        └───────────┼───────────┘
                    ▼
           Professional Charts
                    │
                    ▼
      Report • Clean Dataset • Insights
```

---

# 📂 Project Structure

```text
CoffeeVision/
│
├── data/
│   ├── coffee_sales.xlsx
│   └── coffee_sales_cleaned.csv
│
├── images/
│   ├── store_revenue.png
│   ├── product_categories.png
│   ├── top_products.png
│   ├── unit_price_distribution.png
│   ├── store_share.png
│   └── daily_revenue.png
│
├── main.py
├── report.txt
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

# 📊 Dataset Summary

| Metric                |             Value |
| --------------------- | ----------------: |
| 📦 Total Transactions |       **149,116** |
| 💰 Revenue Generated  |     **$698,812+** |
| ☕ Coffee Sold         |  **214,470 Cups** |
| 🏪 Store Locations    |             **3** |
| 🥤 Product Categories |             **9** |
| 📄 Dataset Size       | **149K+ Records** |

---

# 🛠️ Tech Stack

| Technology            | Purpose                  |
| --------------------- | ------------------------ |
| 🐍 Python             | Programming Language     |
| 🐼 Pandas             | Data Analysis & Cleaning |
| 📊 Matplotlib         | Data Visualization       |
| 📑 OpenPyXL           | Excel File Processing    |
| 📈 Business Analytics | Insight Generation       |

---

# 🎯 Project Objectives

This project was built to:

- 📊 Practice Exploratory Data Analysis (EDA)
- 🐍 Strengthen Python and Pandas skills
- 📈 Transform raw sales data into actionable business insights
- 📉 Create professional data visualizations
- 📄 Automate report generation
- 💼 Simulate a real-world retail analytics workflow

# 📌 Business Questions Answered

✔️ Which store generates the highest revenue?

✔️ Which products sell the most?

✔️ Which products generate the highest revenue?

✔️ What is the average order value?

✔️ Which product categories are most popular?

✔️ How does daily revenue change over time?

✔️ How are product prices distributed?

---

# 📷 Generated Outputs

After running the project:

```text
📁 images/

☕ store_revenue.png

📈 daily_revenue.png

📦 top_products.png

🥤 product_categories.png

💰 unit_price_distribution.png

🥧 store_share.png
```

Additional generated files:

```text
📄 report.txt

💾 coffee_sales_cleaned.csv
```

---

# 🚀 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/codedivaa/CoffeeVision.git
```

### 2️⃣ Navigate to the project

```bash
cd CoffeeVision
```

### 3️⃣ Create a virtual environment

```bash
python3 -m venv .venv
```

### 4️⃣ Activate it

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 5️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 6️⃣ Add the dataset

Place the coffee shop sales dataset inside the `data/` folder.

---

# ▶️ Run

```bash
python main.py
```

---

# 📈 Sample Output

```text
☕ CoffeeVision

Revenue: $698,812+

Transactions: 149,116

Coffee Sold: 214,470

Top Store:
Hell's Kitchen

Analysis Complete!

Charts Generated Successfully.
```

---

# 💡 Key Insights

* ☕ Coffee products contribute the largest share of overall sales.
* 🏪 Hell's Kitchen generated the highest revenue among all store locations.
* 💰 Premium beverages contributed significantly to total revenue.
* 📈 Daily revenue trends help identify demand patterns over time.
* 📦 Product-level analysis highlights best-selling and highest-value items.

---

# 🎯 Skills Demonstrated

* 📊 Exploratory Data Analysis (EDA)
* 🐍 Python Programming
* 🐼 Pandas Data Manipulation
* 📈 Business Analytics
* 📉 Data Visualization
* 📄 Automated Reporting
* 💾 Data Cleaning
* 📊 Statistical Analysis

---

# 🔮 Future Enhancements

* 🌐 Interactive Streamlit Dashboard
* 📈 Plotly Interactive Charts
* 🔍 Advanced Product Filtering
* 📅 Monthly & Seasonal Trend Analysis
* 🤖 Sales Forecasting
* 📦 Inventory Optimization
* ☁️ Cloud Deployment

---

# 🤝 Contributions

Contributions, suggestions, and improvements are always welcome!

If you'd like to enhance CoffeeVision, feel free to fork the repository and submit a pull request.

---

<div align="center">

## ⭐ If you enjoyed this project, consider giving it a Star!

### ☕ Crafted with Python, curiosity, and lots of coffee.

**Made with ❤️ by Codedivaa**

</div>
