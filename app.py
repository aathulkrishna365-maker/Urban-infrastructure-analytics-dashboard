from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load dataset
df = pd.read_csv("indian_roads_dataset.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])


@app.route("/")
def home():

    # -----------------------------
    # KPI Cards
    # -----------------------------
    total_records = len(df)

    total_states = df["state"].nunique()

    total_cities = df["city"].nunique()

    avg_risk = round(df["risk_score"].mean(), 2)

    high_traffic = len(df[df["traffic_density"] == "High"])

    total_casualties = int(df["casualties"].sum())

    total_vehicles = int(df["vehicles_involved"].sum())

    avg_temperature = round(df["temperature"].mean(), 1)

    # -----------------------------
    # Charts
    # -----------------------------

    # Road Types
    road_data = df["road_type"].value_counts()

    # Traffic Density
    traffic_data = df["traffic_density"].value_counts()

    # Accident Severity
    severity_data = df["accident_severity"].value_counts()

    # Weather
    weather_data = df["weather"].value_counts()

    # State Analysis
    state_data = df.groupby("state")["risk_score"].mean().sort_values(ascending=False)

    # Top Cities
    city_data = df["city"].value_counts().head(10)

    # Hour Analysis
    hour_data = df.groupby("hour").size()

    # Monthly Trend
    monthly = df.groupby(df["date"].dt.strftime("%b")).size().reindex(
        ["Jan","Feb","Mar","Apr","May","Jun",
         "Jul","Aug","Sep","Oct","Nov","Dec"],
        fill_value=0
    )

    return render_template(

        "index.html",

        total_records=total_records,
        total_states=total_states,
        total_cities=total_cities,
        avg_risk=avg_risk,
        high_traffic=high_traffic,
        total_casualties=total_casualties,
        total_vehicles=total_vehicles,
        avg_temperature=avg_temperature,

        road_labels=road_data.index.tolist(),
        road_values=road_data.values.tolist(),

        traffic_labels=traffic_data.index.tolist(),
        traffic_values=traffic_data.values.tolist(),

        severity_labels=severity_data.index.tolist(),
        severity_values=severity_data.values.tolist(),

        weather_labels=weather_data.index.tolist(),
        weather_values=weather_data.values.tolist(),

        state_labels=state_data.index.tolist(),
        state_values=state_data.values.tolist(),

        city_labels=city_data.index.tolist(),
        city_values=city_data.values.tolist(),

        hour_labels=hour_data.index.tolist(),
        hour_values=hour_data.values.tolist(),

        month_labels=monthly.index.tolist(),
        month_values=monthly.values.tolist(),

        table=df.head(20).to_dict(orient="records"),
        columns=df.columns.tolist()
    )


if __name__ == "__main__":
    app.run(debug=True)