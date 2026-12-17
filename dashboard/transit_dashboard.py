
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="TransitPulse | Bengaluru",
    page_icon="🚌",
    layout="wide"
)

st.title("🚌 TransitPulse")
st.subheader("Your smarter Bengaluru public transport companion")

st.info(
    "Prototype using sample data. Passenger predictions use "
    "synthetic training data, not actual BMTC passenger counts."
)

try:
    # Load routes and stops
    response = requests.get(f"{API_URL}/stops", timeout=5)
    response.raise_for_status()
    stops = response.json()["stops"]

    stop_names = sorted(set(
        item["stop_name"] for item in stops
    ))

    routes_response = requests.get(
        f"{API_URL}/routes", timeout=5
    )
    routes_response.raise_for_status()
    routes = routes_response.json()["routes"]

    route_ids = [route["route_id"] for route in routes]

    # Network overview
    st.header("🚌 Network Overview")

    c1, c2, c3 = st.columns(3)
    c1.metric("Sample Routes", len(routes))
    c2.metric("Sample Stops", len(stop_names))
    c3.metric("City", "Bengaluru")

    st.divider()

    # Journey planner
    st.header("🧭 Plan Your Journey")

    col1, col2 = st.columns(2)

    with col1:
        start = st.selectbox(
            "Starting Stop",
            stop_names
        )

    with col2:
        destinations = [
            name for name in stop_names if name != start
        ]

        destination = st.selectbox(
            "Destination",
            destinations
        )

    if st.button("Find My Journey", type="primary"):
        result = requests.get(
            f"{API_URL}/journeys",
            params={
                "start": start,
                "destination": destination
            },
            timeout=10
        )
        result.raise_for_status()

        journeys = result.json()["journeys"]

        if not journeys:
            st.warning("No direct sample journey found.")
        else:
            st.success(
                f"Found {len(journeys)} journey option(s)!"
            )

            for journey in journeys:
                st.subheader(journey["route_name"])

                a, b, c = st.columns(3)

                a.metric("Route ID", journey["route_id"])
                b.metric("Stops", journey["number_of_stops"])
                c.metric(
                    "Estimated Time",
                    f'{journey["estimated_travel_time_minutes"]} min'
                )

                st.write(" → ".join(journey["stops"]))

    st.divider()

    # AI passenger demand prediction
    st.header("🤖 AI Passenger Demand Prediction")

    st.write(
        "Estimate passenger demand for a selected route and travel time."
    )

    col1, col2 = st.columns(2)

    with col1:
        selected_route = st.selectbox(
            "Select Bus Route",
            route_ids
        )

    with col2:
        selected_hour = st.slider(
            "Select Travel Hour",
            min_value=0,
            max_value=23,
            value=8
        )

    is_weekend = st.checkbox("Is this a weekend?")

    if st.button("Predict Passenger Demand", type="primary"):
        with st.spinner("AI model is predicting demand..."):
            prediction_response = requests.get(
                f"{API_URL}/demand/predict",
                params={
                    "route_id": selected_route,
                    "hour": selected_hour,
                    "is_weekend": is_weekend
                },
                timeout=10
            )
            prediction_response.raise_for_status()
            prediction = prediction_response.json()

        st.success("Passenger demand prediction completed!")

        p1, p2 = st.columns(2)

        p1.metric(
            "Predicted Passengers",
            prediction["predicted_passengers"]
        )

        p2.metric(
            "Demand Level",
            prediction["demand_level"]
        )

        st.write("**Selected Route:**", prediction["route_id"])
        st.write("**Travel Hour:**", f'{prediction["hour"]}:00')

        st.caption(
            "Prediction generated using a Random Forest model "
            "trained on synthetic data."
        )

    st.divider()

    # Passenger demand comparison chart
    st.header("📊 Passenger Demand Comparison")

    st.write(
        "Compare predicted passenger demand across all sample routes."
    )

    chart_hour = st.slider(
        "Select hour for route comparison",
        min_value=0,
        max_value=23,
        value=8,
        key="chart_hour"
    )

    chart_weekend = st.checkbox(
        "Compare weekend demand",
        key="chart_weekend"
    )

    demand_data = []

    with st.spinner("Calculating demand for all routes..."):
        for route_id in route_ids:
            prediction_response = requests.get(
                f"{API_URL}/demand/predict",
                params={
                    "route_id": route_id,
                    "hour": chart_hour,
                    "is_weekend": chart_weekend
                },
                timeout=10
            )

            prediction_response.raise_for_status()
            prediction = prediction_response.json()

            demand_data.append({
                "Route": route_id,
                "Predicted Passengers":
                    prediction["predicted_passengers"],
                "Demand Level": prediction["demand_level"]
            })

    demand_df = pd.DataFrame(demand_data)

    fig = px.bar(
        demand_df,
        x="Route",
        y="Predicted Passengers",
        color="Demand Level",
        title=f"Predicted Passenger Demand at {chart_hour}:00",
        text="Predicted Passengers",
        hover_data=["Demand Level"]
    )

    fig.update_layout(
        xaxis_title="Sample Bus Route",
        yaxis_title="Predicted Passengers",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "All values are estimates from synthetic training data, "
        "not actual BMTC passenger counts."
    )

    st.divider()

    # Sample stop map
    st.header("🗺️ Explore Bengaluru Sample Stop Map")

    st.caption(
        "Approximate illustrative coordinates, "
        "not verified BMTC locations."
    )

    coordinates = pd.read_csv(
        "data/raw/stop_coordinates.csv",
        encoding="utf-8-sig"
    )

    transport_map = folium.Map(
        location=[12.9716, 77.5946],
        zoom_start=11
    )

    for _, stop in coordinates.iterrows():
        folium.Marker(
            location=[
                stop["latitude"],
                stop["longitude"]
            ],
            tooltip=stop["stop_name"],
            popup=f'Bus Stop: {stop["stop_name"]}',
            icon=folium.Icon(
                color="blue",
                icon="bus",
                prefix="fa"
            )
        ).add_to(transport_map)

    st_folium(
        transport_map,
        width=None,
        height=500,
        use_container_width=True
    )

    st.divider()

    # Available sample routes
    st.subheader("Available Sample Routes")

    st.dataframe(
        routes,
        use_container_width=True,
        hide_index=True
    )

except requests.exceptions.RequestException as error:
    st.error(f"API connection error: {error}")

except FileNotFoundError:
    st.error("Stop coordinate file not found.")

st.divider()

st.caption(
    "TransitPulse | Bengaluru Public Transport Assistant | Prototype v1.5"
)
