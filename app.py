import streamlit as st
import pandas as pd

st.set_page_config(page_title="New Store Allocation", layout="wide")
st.title("🛍️ New Store Allocation Software")

st.sidebar.header("Upload Input Files")

store_file = st.sidebar.file_uploader("Store Master", type=["xlsx"])
style_file = st.sidebar.file_uploader("Style Master", type=["xlsx"])
curve_file = st.sidebar.file_uploader("Size Curve", type=["xlsx"])
stock_file = st.sidebar.file_uploader("Warehouse Stock", type=["xlsx"])

if store_file and style_file and curve_file and stock_file:
    stores = pd.read_excel(store_file)
    styles = pd.read_excel(style_file)
    curves = pd.read_excel(curve_file)
    stock = pd.read_excel(stock_file)

    allocation = []

    for _, store in stores.iterrows():
        for _, style in styles.iterrows():
            curve = curves[curves["category"] == style["category"]]
            wh = stock[stock["style"] == style["style"]]

            depth = style["depth"]

            for _, c in curve.iterrows():
                size_qty = round(depth * c["pct"])
                available = wh[wh["size"] == c["size"]]["qty"].sum()
                final_qty = min(size_qty, available)

                if final_qty > 0:
                    allocation.append([
                        store["store_code"],
                        store["store_size"],
                        style["style"],
                        c["size"],
                        final_qty
                    ])

    result = pd.DataFrame(
        allocation,
        columns=["Store", "Store Size", "Style", "Size", "Qty"]
    )

    st.subheader("📊 Allocation Output")
    st.dataframe(result, use_container_width=True)

    st.download_button(
        "⬇️ Download Allocation",
        result.to_csv(index=False),
        "new_store_allocation.csv"
    )

else:
    st.info("⬅️ Upload all files to generate allocation")
