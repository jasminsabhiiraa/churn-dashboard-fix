import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# =====================
# LOAD DATA (DARI LINK)
# =====================
url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
data = pd.read_csv(url)

# lowercase kolom agar konsisten
data.columns = data.columns.str.lower()

# =====================
# DASH APP
# =====================
app = Dash(__name__)
server = app.server   # WAJIB untuk Render

# =====================
# LAYOUT
# =====================
app.layout = html.Div([
    html.H1("Customer Churn Dashboard"),

    html.H3(id="churn-rate"),

    dcc.Dropdown(
        id="churn-filter",
        options=[
            {"label": "All", "value": "All"},
            {"label": "Churn = Yes", "value": "Yes"},
            {"label": "Churn = No", "value": "No"}
        ],
        value="All",
        clearable=False,
        style={"width": "300px"}
    ),

    dcc.Slider(
        id="tenure-slider",
        min=data["tenure"].min(),
        max=data["tenure"].max(),
        step=1,
        value=data["tenure"].max(),
        tooltip={"placement": "bottom", "always_visible": True}
    ),

    dcc.Graph(id="scatter-plot")
])

# =====================
# CALLBACK (INTERAKTIF)
# =====================
@app.callback(
    Output("scatter-plot", "figure"),
    Output("churn-rate", "children"),
    Input("churn-filter", "value"),
    Input("tenure-slider", "value")
)
def update_dashboard(churn_value, max_tenure):
    df = data[data["tenure"] <= max_tenure]

    if churn_value != "All":
        df = df[df["churn"] == churn_value]

    churn_rate = (df["churn"] == "Yes").mean() * 100

    fig = px.scatter(
        df,
        x="tenure",
        y="monthlycharges",
        color="churn",
        title="Tenure vs Monthly Charges"
    )

    return fig, f"Churn Rate: {churn_rate:.2f}%"

# =====================
# RUN APP
# =====================
if __name__ == "__main__":
    app.run()