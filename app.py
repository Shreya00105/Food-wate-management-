import streamlit as st
import pandas as pd
import plotly.express as px
from db import run_query, read_food, create_food, update_food, delete_food, load_data
from queries import queries
from queries import run_queries 

st.set_page_config(page_title="Local Food Wastage Management", layout="wide")

# Load data only once
if "data_loaded" not in st.session_state:
    try:
        load_data()
        st.session_state["data_loaded"] = True
    except Exception as e:
        st.warning("⚠️ Could not load CSVs. Please ensure they exist.")
        st.text(str(e))

menu = ["Home", "Operations", "Queries", "Dashboard"]
choice = st.sidebar.radio("Navigation", menu)

if choice == "Home":
    st.title("🍲 Local Food Wastage Management System")
    st.markdown("This platform connects **food providers** with **receivers** to reduce wastage.")

elif choice == "Operations":
    st.subheader("Manage Food Listings")
    df = read_food()
    if df.empty:
        st.warning("⚠️ No food data available.")
    else:
        st.dataframe(df)

    with st.expander("➕ Add New Food"):
        food_name = st.text_input("Food Name")
        qty = st.number_input("Quantity", min_value=1)
        expiry = st.date_input("Expiry Date")
        provider_id = st.number_input("Provider ID", min_value=1)
        provider_type = st.text_input("Provider Type")
        location = st.text_input("Location")
        food_type = st.text_input("Food Type")
        meal_type = st.text_input("Meal Type")
        if st.button("Add Food"):
            create_food(food_name, qty, expiry, provider_id, provider_type, location, food_type, meal_type)
            st.success("✅ Food Added!")

    with st.expander("✏️ Update Food Quantity"):
        food_id = st.number_input("Food ID to Update", min_value=1)
        new_qty = st.number_input("New Quantity", min_value=1)
        if st.button("Update"):
            update_food(food_id, new_qty)
            st.success("✅ Updated!")

    with st.expander("🗑️ Delete Food"):
        food_id = st.number_input("Food ID to Delete", min_value=1)
        if st.button("Delete"):
            delete_food(food_id)
            st.success("✅ Deleted!")

elif choice == "Queries":
    st.subheader("📊 Analysis with Queries")
    q_choice = st.selectbox("Select Query", list(queries.keys()))
    df = run_query(queries[q_choice])

    if df.empty:
        st.warning("⚠️ No data returned. Check if the table exists.")
    else:
        st.dataframe(df)
        if df.shape[1] >= 2:
            fig = px.bar(df, x=df.columns[0], y=df.columns[1])
            st.plotly_chart(fig, use_container_width=True)


elif choice == "Dashboard":
    st.subheader("📈 Dashboard")
    df = read_food()
    if not df.empty:
        col1, col2 = st.columns(2)
        with col1:
            fig1 = px.histogram(df, x="Food_Type")
            st.plotly_chart(fig1)
        with col2:
            fig2 = px.pie(df, names="Meal_Type")
            st.plotly_chart(fig2)
    else:
        st.warning("⚠️ No data available for dashboard.")

