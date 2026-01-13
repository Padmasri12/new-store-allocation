import streamlit as st
import pandas as pd

st.set_page_config(page_title="New Store Allocation", layout="wide")

st.title("🛍️ New Store Allocation Software")

st.markdown("Upload store & stock files to generate allocation")

# Upload files
store_file = st.file_uploader("Upload Store Master", type=["xlsx"])
stock_file = st.file_uploader("Upload Stock File", type=["xlsx"])

if store_file and stock_file:
    stores = pd.read_excel(store_file)
    stock = pd.read_excel(stock_file)

    new_stores = stores[stores["Store_Type"] == "New"]
    store_count = len(new_stores)

    allocation = []

    for _, row in stock.iterrows():
        per_store_qty = row["Total_Stock"] // store_count
        for store in new_stores["Store"]:
            allocation.append([
                store,
                row["Style"],
                row["Category"],
                per_store_qty
            ])

    allocation_df = pd.DataFrame(
        allocation,
        columns=["Store", "Style", "Category", "Allocated_Qty"]
    )

    st.subheader("📊 Allocation Result")
    st.dataframe(allocation_df)

    st.download_button(
        "⬇️ Download Allocation",
        allocation_df.to_csv(index=False),
        "new_store_allocation.csv",
        "text/csv"
    )
else:
    st.info("Please upload both files to proceed")



