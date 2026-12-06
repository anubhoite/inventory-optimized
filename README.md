# 📦 Smart Inventory Optimization System

## 📌 Project Overview

The Smart Inventory Optimization System is a Python-based interactive dashboard developed using Streamlit to analyze inventory data and support better inventory management decisions.

The system combines inventory, retail, shop, supply chain, and warehouse datasets to identify product movement, calculate inventory turnover, monitor stock levels, and generate reorder recommendations.

## 🎯 Project Objectives

- Analyze inventory and product sales data.
- Identify fast-moving, medium-moving, and slow-moving products.
- Calculate inventory turnover ratios.
- Calculate reorder levels using average daily sales and supplier lead time.
- Identify products with low stock levels.
- Analyze product profitability.
- Monitor warehouse utilization.

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- Streamlit
- CSV Datasets

## ✨ Key Features

1. **Data Cleaning:** Handles missing values and prepares datasets for analysis.
2. **Product Classification:** Classifies products as fast-moving, medium-moving, or slow-moving.
3. **Inventory Turnover Analysis:** Calculates inventory turnover ratios.
4. **Reorder Level Calculation:** Uses average daily sales and supplier lead time.
5. **Stock Alert System:** Identifies products requiring replenishment.
6. **Profit Analysis:** Analyzes product profitability and assigns priority levels.
7. **Warehouse Utilization:** Calculates warehouse stock utilization.
8. **Smart Recommendations:** Suggests restocking or discount actions based on inventory conditions.
9. **Interactive Dashboard:** Displays KPIs, charts, inventory tables, and product filters.

## 📂 Project Structure

```text
inventory-optimized/
│
├── README.md
├── main.py
├── inventory_project internship.py
├── inventory.csv
├── own_shop_data.csv
├── retail_stock.csv
├── Supply_chain.csv
├── Warehouse.csv
└── requirements.txt
```

## 📊 Datasets

The project uses five CSV datasets:

- inventory.csv
- own_shop_data.csv
- retail_stock.csv
- Supply_chain.csv
- Warehouse.csv

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/anubhoite/inventory-optimized.git
```

### 2. Navigate to the project folder

```bash
cd inventory-optimized
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run main.py
```

### 5. Upload the datasets

Upload all five CSV datasets through the dashboard to view inventory analysis and recommendations.

## 📈 Dashboard Outputs

- Total Products
- Average Inventory Turnover
- Average Reorder Level
- Product Movement Classification
- Inventory Stock Status
- Warehouse Utilization
- Product Profit Analysis
- Inventory Recommendations

## 👩‍💻 Author

**Anushka Shivaji Bhoite**

GitHub: https://github.com/anubhoite

## 📝 Conclusion

This project demonstrates practical applications of Python, data analysis, data visualization, and interactive dashboard development to support inventory management and data-driven decision-making.
