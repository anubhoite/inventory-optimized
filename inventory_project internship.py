import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# -------------------------------
# Page Config + UI
# -------------------------------
st.set_page_config(page_title="Inventory Dashboard", layout="wide")

st.markdown("""
<style>
.big-title {
    font-size:30px;
    font-weight:bold;
    color:#2E86C1;
}
.card {
    background-color:#F8F9F9;
    padding:15px;
    border-radius:10px;
    box-shadow:2px 2px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">📦 Smart Inventory Optimization Dashboard</p>', unsafe_allow_html=True)

# -------------------------------
# File Upload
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
    # Cleaning
    # -------------------------------
    inventory.columns = inventory.columns.str.strip()

    for df in [inventory, retail, supply, warehouse, shop]:
        df.fillna(0, inplace=True)

    # -------------------------------
    # Turnover Ratio
    # -------------------------------
    inventory['turnover_ratio'] = inventory['Sales_quantity'] / inventory['Stock_Quantity'].replace(0, 1)

    def classify(r):
        if r > 0.7:
            return "Fast Moving"
        elif r < 0.3:
            return "Slow Moving"
        else:
            return "Medium"

    inventory['category'] = inventory['turnover_ratio'].apply(classify)

    # -------------------------------
    # Daily Sales
    # -------------------------------
    retail_group = retail.groupby('Product_ID')['Units_Sold'].mean().reset_index()
    retail_group.rename(columns={'Units_Sold': 'avg_daily_sales'}, inplace=True)

    inventory = pd.merge(inventory, retail_group, on='Product_ID', how='left')

    # -------------------------------
    # Lead Time
    # -------------------------------
    supply = supply[['Product_ID', 'Lead_Time_Days']]
    inventory = pd.merge(inventory, supply, on='Product_ID', how='left')

    # -------------------------------
    # Reorder Level
    # -------------------------------
    inventory['reorder_level'] = inventory['avg_daily_sales'] * inventory['Lead_Time_Days']

    # -------------------------------
    # Stock Status
    # -------------------------------
    inventory['stock_status'] = inventory.apply(
        lambda x: "Low Stock" if x['Stock_Quantity'] < x['reorder_level'] else "Safe",
        axis=1
    )

    # -------------------------------
    # Profit Analysis
    # -------------------------------
    profit_data = shop.groupby('Product_ID')['Profit'].sum().reset_index()
    inventory = pd.merge(inventory, profit_data, on='Product_ID', how='left')

    inventory['priority'] = inventory['Profit'].apply(
        lambda x: "High" if x > 5000 else "Low"
    )

    # -------------------------------
    # Recommendation System
    # -------------------------------
    def recommendation(row):
        if row['category'] == "Slow Moving":
            return "Give discount / reduce stock"
        elif row['stock_status'] == "Low Stock":
            return "Reorder immediately"
        else:
            return "Stock is fine"

    inventory['recommendation'] = inventory.apply(recommendation, axis=1)

    # -------------------------------
    # Warehouse Utilization
    # -------------------------------
    warehouse['utilization'] = warehouse['Current_Stock'] / warehouse['Capacity']

    # -------------------------------
    # Sidebar Filter
    # -------------------------------
    st.sidebar.header("🔍 Filters")
    category_filter = st.sidebar.selectbox("Select Category", inventory['category'].unique())
    filtered_data = inventory[inventory['category'] == category_filter]

    # -------------------------------
    # KPI Cards
    # -------------------------------
    st.subheader("📊 Key Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.markdown(f"<div class='card'>Total Products<br><h2>{len(inventory)}</h2></div>", unsafe_allow_html=True)
    col2.markdown(f"<div class='card'>Avg Turnover<br><h2>{round(inventory['turnover_ratio'].mean(),2)}</h2></div>", unsafe_allow_html=True)
    col3.markdown(f"<div class='card'>Avg Reorder<br><h2>{round(inventory['reorder_level'].mean(),2)}</h2></div>", unsafe_allow_html=True)
    col4.markdown(f"<div class='card'>Low Stock<br><h2>{(inventory['stock_status']=='Low Stock').sum()}</h2></div>", unsafe_allow_html=True)

    # -------------------------------
    # Highlight Table
    # -------------------------------
    def highlight(row):
        if row['stock_status'] == "Low Stock":
            return ['background-color: #FFCCCC']*len(row)
        elif row['category'] == "Fast Moving":
            return ['background-color: #CCFFCC']*len(row)
        else:
            return ['']*len(row)

    st.subheader("📋 Full Inventory Data")
    st.dataframe(inventory.style.apply(highlight, axis=1))

    # -------------------------------
    # Charts
    # -------------------------------
    st.subheader("📈 Turnover Ratio")
    st.bar_chart(inventory.set_index('Product_Name')['turnover_ratio'])

    st.subheader("📊 Category Distribution")
    fig, ax = plt.subplots()
    inventory['category'].value_counts().plot.pie(autopct='%1.1f%%', ax=ax)
    ax.set_ylabel('')
    st.pyplot(fig)

    # -------------------------------
    # Filtered Data
    # -------------------------------
    st.subheader("🔍 Filtered Data")
    st.dataframe(filtered_data)

    # -------------------------------
    # Warehouse
    # -------------------------------
    st.subheader("🏢 Warehouse Utilization")
    st.dataframe(warehouse)

    # -------------------------------
    # Insights
    # -------------------------------
    st.subheader("📢 Business Insights")

    fast = inventory[inventory['category'] == "Fast Moving"].shape[0]
    slow = inventory[inventory['category'] == "Slow Moving"].shape[0]

    if slow > fast:
        st.error("⚠️ High number of slow-moving products. Offer discounts.")
    else:
        st.success("✅ Inventory is balanced and performing well.")

    low_stock = (inventory['stock_status'] == "Low Stock").sum()
    st.warning(f"⚠️ {low_stock} products need immediate reorder!")

    # -------------------------------
    # Download Button
    # -------------------------------
    csv = inventory.to_csv(index=False)

    st.download_button(
        label="📥 Download Report",
        data=csv,
        file_name="inventory_report.csv",
        mime="text/csv"
    )

else:
    st.info("📂 Please upload all datasets to run the system.")