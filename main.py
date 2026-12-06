import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.title("📦 Smart Inventory Optimization System")

# -------------------------------
# Upload Files
# -------------------------------
inventory_file = st.file_uploader("Upload Inventory Dataset", type=["csv"])
retail_file = st.file_uploader("Upload Retail Dataset", type=["csv"])
supply_file = st.file_uploader("Upload Supply Chain Dataset", type=["csv"])
warehouse_file = st.file_uploader("Upload Warehouse Dataset", type=["csv"])
shop_file = st.file_uploader("Upload Shop Dataset", type=["csv"])

# -------------------------------
# Main Logic
# -------------------------------
if inventory_file and retail_file and supply_file and warehouse_file and shop_file:

    inventory = pd.read_csv(inventory_file)
    retail = pd.read_csv(retail_file)
    supply = pd.read_csv(supply_file)
    warehouse = pd.read_csv(warehouse_file)
    shop = pd.read_csv(shop_file)

    # -------------------------------
    # Data Cleaning
    # -------------------------------
    inventory.columns = inventory.columns.str.strip()
    inventory.fillna(0, inplace=True)
    retail.fillna(0, inplace=True)
    supply.fillna(0, inplace=True)
    warehouse.fillna(0, inplace=True)
    shop.fillna(0, inplace=True)

    # -------------------------------
    # Turnover Ratio
    # -------------------------------
    inventory['turnover_ratio'] = inventory['Sales_quantity'] / inventory['Stock_Quantity'].replace(0, 1)

    # -------------------------------
    # Fast / Slow Classification
    # -------------------------------
    def classify(r):
        if r > 0.7:
            return "Fast Moving"
        elif r < 0.3:
            return "Slow Moving"
        else:
            return "Medium"

    inventory['category'] = inventory['turnover_ratio'].apply(classify)

    # -------------------------------
    # Daily Sales (Retail Data)
    # -------------------------------
    retail_group = retail.groupby('Product_ID')['Units_Sold'].mean().reset_index()
    retail_group.rename(columns={'Units_Sold': 'avg_daily_sales'}, inplace=True)

    inventory = pd.merge(inventory, retail_group, on='Product_ID', how='left')

    # -------------------------------
    # Lead Time (Supply Data)
    # -------------------------------
    supply = supply[['Product_ID', 'Lead_Time_Days']]
    inventory = pd.merge(inventory, supply, on='Product_ID', how='left')

    # -------------------------------
    # Reorder Level
    # -------------------------------
    inventory['reorder_level'] = inventory['avg_daily_sales'] * inventory['Lead_Time_Days']

    # -------------------------------
    # Stock Alert System (🔥)
    # -------------------------------
    inventory['stock_status'] = inventory.apply(
        lambda x: "⚠️ Low Stock" if x['Stock_Quantity'] < x['reorder_level'] else "✅ Safe",
        axis=1
    )

    # -------------------------------
    # Profit Analysis (Shop Data)
    # -------------------------------
    profit_data = shop.groupby('Product_ID')['Profit'].sum().reset_index()
    inventory = pd.merge(inventory, profit_data, on='Product_ID', how='left')

    inventory['priority'] = inventory['Profit'].apply(
        lambda x: "High" if x > 5000 else "Low"
    )

    # -------------------------------
    # Smart Recommendation System (🔥🔥)
    # -------------------------------
    def recommendation(row):
        if row['category'] == "Slow Moving":
            return "Give discount / reduce stock"
        elif row['stock_status'] == "⚠️ Low Stock":
            return "Reorder immediately"
        else:
            return "Stock is fine"

    inventory['recommendation'] = inventory.apply(recommendation, axis=1)

    # -------------------------------
    # Warehouse Utilization (🔥)
    # -------------------------------
    warehouse['utilization'] = warehouse['Current_Stock'] / warehouse['Capacity']

    # -------------------------------
    # KPI Metrics
    # -------------------------------
    st.subheader("📌 Key Metrics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Products", len(inventory))
    col2.metric("Avg Turnover", round(inventory['turnover_ratio'].mean(), 2))
    col3.metric("Avg Reorder Level", round(inventory['reorder_level'].mean(), 2))

    # -------------------------------
    # Main Table
    # -------------------------------
    st.subheader("📊 Final Inventory Data")
    st.dataframe(inventory)

    # -------------------------------
    # Graphs
    # -------------------------------
    st.subheader("📈 Turnover Ratio")
    st.bar_chart(inventory.set_index('Product_Name')['turnover_ratio'])

    st.subheader("📊 Product Categories")
    fig, ax = plt.subplots()
    inventory['category'].value_counts().plot.pie(autopct='%1.1f%%', ax=ax)
    ax.set_ylabel('')
    st.pyplot(fig)

    # -------------------------------
    # Warehouse Section
    # -------------------------------
    st.subheader("🏢 Warehouse Utilization")
    st.dataframe(warehouse)

    # -------------------------------
    # Insights
    # -------------------------------
    st.subheader("📢 Insights")

    fast = inventory[inventory['category'] == "Fast Moving"].shape[0]
    slow = inventory[inventory['category'] == "Slow Moving"].shape[0]

    st.write(f"✅ Fast Moving Products: {fast}")
    st.write(f"⚠️ Slow Moving Products: {slow}")

    if slow > fast:
        st.warning("Too many slow-moving products. Consider discounts.")
    else:
        st.success("Inventory is balanced.")

    # -------------------------------
    # Filter
    # -------------------------------
    st.subheader("🔍 Filter Products")
    category_filter = st.selectbox("Select Category", inventory['category'].unique())
    st.dataframe(inventory[inventory['category'] == category_filter])

else:
    st.info("Please upload all datasets to run the system.")