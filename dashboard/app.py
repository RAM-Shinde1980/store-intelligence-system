import streamlit as st
import requests
import time

st.set_page_config(page_title="Retail Analytics Dashboard")

st.title("🛍️ Retail Analytics Live Dashboard")

API_URL = "http://127.0.0.1:8000"

# refresh button
if st.button("Refresh Data"):
    st.rerun()

placeholder = st.empty()

while True:

    try:
        # =========================
        # GET API DATA
        # =========================
        metrics_response = requests.get(f"{API_URL}/metrics")
        events_response = requests.get(f"{API_URL}/events")

        metrics = metrics_response.json()
        events = events_response.json()

        # =========================
        # SAFE VALUE EXTRACTION
        # =========================
        entries = metrics.get("entries", 0)
        exits = metrics.get("exits", 0)
        inside = metrics.get("inside", 0)

        # =========================
        # DASHBOARD UI
        # =========================
        with placeholder.container():

            st.subheader("📊 Metrics")

            col1, col2, col3 = st.columns(3)

            col1.metric("Entries", entries)
            col2.metric("Exits", exits)
            col3.metric("Inside", inside)

            st.divider()

            st.subheader("📡 Latest Events")

            event_list = events.get("events", [])

            if len(event_list) == 0:
                st.info("No events detected yet")

            else:
                # show latest 10 events
                latest_events = event_list[-10:]

                for event in reversed(latest_events):
                    st.write(event)

        time.sleep(2)

    except Exception as e:
        st.error(f"Dashboard Error: {e}")
        time.sleep(2)