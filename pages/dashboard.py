import streamlit as st
import pandas as pd
import os

from app.cyber_security.dashboard_utils import load_all_dashboard_data, load_cyber_incidents_csv
from app.cyber_security.cyber_incidents import (
    insert_incident,
    update_incident_status,
    delete_incident,
    create_table  # ensure SQLite table exists
)


st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

# -------------------------
# Session/Login check
# -------------------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("You must log in first!")
    if st.button("Go to Login Page"):
        st.switch_page("homePage")
    st.stop()

st.title("📊 Multi-Domain Intelligence Platform Dashboard")
st.success(f"Welcome, **{st.session_state.username}**!")

# -------------------------
# Sidebar Menu
# -------------------------
menu = ["Dashboard","CRUD", "Need Help/Ai", "Logout"]
choice = st.sidebar.selectbox("Main Menu", menu)
st.sidebar.empty()
st.write("DEBUG: Sidebar cleared from dashboard.py")


# -------------------------
# Dashboard Overview 
# -------------------------
if choice == "Dashboard":
    st.subheader("Dashboard Overview")
    cyber_df, dataset_df, it_df = load_all_dashboard_data()

    st.markdown("### Cyber Incidents ")
    if not cyber_df.empty:
        st.dataframe(cyber_df, use_container_width=True)
        # --- Add Objectives ---
        st.markdown("""
    **Objective:**
    - Identify threat trends, specifically a phishing spike.
    - Analyze response bottlenecks, focusing on which threat category has the longest unresolved backlog.
    """)
    else:
         st.info("cyber_incidents.csv missing or empty.")

    st.markdown("### Dataset Metadata")
    if not dataset_df.empty:
        st.dataframe(dataset_df, use_container_width=True)
        st.markdown("""
    **Objective:**
    - Analyze dataset resource consumption (size/rows)
    - Analyze data source dependency to recommend data governance and archiving policies.
    """)
    else:
        st.info("datasets_metadata.csv missing or empty.")

    st.markdown("### IT Tickets")
    if not it_df.empty:
        st.dataframe(it_df, use_container_width=True)
        st.markdown("""
    **Objective:**
    - Pinpoint the staff member or process stage 
    - (e.g., "Waiting for User" status) that is causing the greatest delay in ticket resolution.
    """)
    else:
        st.info("it_tickets.csv missing or empty.")

# -------------------------
# CRUD Sidebar (SQLite)
# -------------------------
elif choice == "CRUD":
    st.subheader("Manage Cyber Incidents (CRUD)")

    create_table()  # ensure the SQLite table exists

    crud_action = st.selectbox("Select Action", ["Add Incident", "Update Status", "Delete Incident"])

    if crud_action == "Add Incident":
        incident_id = st.number_input("Incident ID", min_value=1, step=1)
        timestamp = st.text_input("Timestamp (YYYY-MM-DD HH:MM:SS)")
        severity = st.selectbox("Severity", ["Low","Medium","High","Critical"])
        category = st.text_input("Category")
        status = st.selectbox("Status", ["Open","In Progress","Closed","Resolved"])
        description = st.text_area("Description")

        if st.button("Add Incident"):
            insert_incident({
                "incident_id": incident_id,
                "timestamp": timestamp,
                "severity": severity,
                "category": category,
                "status": status,
                "description": description
            })
            st.success("Incident added successfully!")

    elif crud_action == "Update Status":
        incident_id = st.number_input("Incident ID", min_value=1, step=1, key="update_id")
        new_status = st.selectbox("New Status", ["Open","In Progress","Closed","Resolved"], key="update_status")
        if st.button("Update Status"):
            update_incident_status(incident_id, new_status)
            st.success("Incident status updated!")

    elif crud_action == "Delete Incident":
        incident_id = st.number_input("Incident ID", min_value=1, step=1, key="delete_id")
        if st.button("Delete"):
            delete_incident(incident_id)
            st.success("Incident deleted!")

# -------------------------
# Need Help Section
# -------------------------
elif choice == "Need Help/Ai":
    from app.help.need_help import show_need_help_page
    show_need_help_page()

# -------------------------
# Logout
# -------------------------
elif choice == "Logout":
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.success("Logged out successfully!")
    st.switch_page("homePage")
