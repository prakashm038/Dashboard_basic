import plotly.express as px
import pandas as pd

from data_loader import get_years, get_values
from valuation_metrics import get_fcff


def create_chart(metric_name, title):

    if metric_name == "FCFF":

        years = [
            "2026",
            "2027",
            "2028",
            "2029",
            "2030",
            "2031",
            "2032",
        ]

        values = get_fcff()

    else:

        years = get_years()

        values = get_values(metric_name)

        years = years[:len(values)]

    values = pd.to_numeric(values, errors="coerce")

    fig = px.line(
        x=years,
        y=values,
        markers=True,
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8),
    )

    fig.update_layout(
        title=title,
        template="plotly_dark",
        paper_bgcolor="#111827",
        plot_bgcolor="#1F2937",
        font=dict(
            color="white",
            size=14,
        ),
        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20,
        ),
        title_x=0.5,
        xaxis_title="",
        yaxis_title="",
        hovermode="x unified",
    )

    fig.update_xaxes(
        showgrid=False,
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#374151",
    )

    return fig