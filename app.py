






import folium
import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_folium import st_folium

st.set_page_config(page_title="Me The Change - Pune", layout="wide")
st.title(" Me The Change — Pune Operations")
RAW_URL = "https://docs.google.com/spreadsheets/d/1qZFm1JPElRVDspfTXHBqsyvXm5HdXi-vZ2afhIrmZog/edit?gid=0#gid=0"
BASE = RAW_URL.split("/edit")[0]
LOCATIONS_URL = BASE + "/gviz/tq?tqx=out:csv&sheet=Locations"
LOGS_URL = BASE + "/gviz/tq?tqx=out:csv&gid=1531893467"
tab1, tab2 = st.tabs(["Pune Needs Map", " Live Food Tracker"])

with tab1:
  st.subheader("Hospitals & Orphanages in Pune")
  loc_df = pd.read_csv(LOCATIONS_URL).dropna(subset=["Latitude", "Longitude"])
  pune_map = folium.Map(location=[18.5204, 73.8567], zoom_start=12)

  for _, row in loc_df.iterrows():
    pin_color = "red" if row["Status"] == "Needs Food" else "green"
    folium.Marker(
        location=[row["Latitude"], row["Longitude"]],
        popup=f"{row['Name']} ({row['Status']})",
        tooltip=row["Name"],
        icon=folium.Icon(color=pin_color),
    ).add_to(pune_map)

  st_folium(pune_map, width=900, height=450)
  st.dataframe(loc_df[["Name", "Type", "Area", "Status", "Contact"]])

with tab2:
  st.subheader("Meals Delivered")
  if st.button(" Refresh Data"):
    st.rerun()
  try:
    logs_df = pd.read_csv(LOGS_URL)
    if logs_df.empty:
      st.info("No meals logged yet! Fill out the Google Form to see charts.")
    else:
      st.metric(
          "Total Meals Distributed", int(logs_df["Meals Distributed"].sum())
      )
      fig = px.bar(logs_df, x="Location", y="Meals Distributed", color="Shift")
      st.plotly_chart(fig)
      st.dataframe(logs_df)
  except Exception:
    st.info("Waiting for the first form entry!")