from dash import Dash, html, dcc

from data_loader import get_values
from valuation_metrics import (
    get_beta,
    get_wacc,
    get_enterprise_value,
    get_equity_value,
    get_intrinsic_value,
    get_fcff,
)
from charts import create_chart

app = Dash(__name__)

app.title = "Finance Dashboard"


def latest(metric):

    values = get_values(metric)

    if not values:
        return 0

    return values[-1]


revenue = latest("Sales")
ebitda = latest("EBITDA")
gross_profit = latest("Gross Profit")
fcff = get_fcff()[-1]


def card(title, value):

    return html.Div(

        [

            html.H4(
                title,
                style={
                    "color": "#9CA3AF",
                    "marginBottom": "10px",
                },
            ),

            html.H2(
                value,
                style={
                    "color": "white",
                    "margin": "0px",
                },
            ),

        ],

        style={
            "backgroundColor": "#1F2937",
            "padding": "20px",
            "borderRadius": "12px",
            "boxShadow": "0 0 8px rgba(0,0,0,0.4)",
        },

    )


app.layout = html.Div(

    style={
        "backgroundColor": "#111827",
        "padding": "25px",
        "fontFamily": "Arial",
    },

    children=[

        html.H1(

            "Financial Dashboard",

            style={
                "color": "white",
                "textAlign": "center",
                "marginBottom": "35px",
            },

        ),

        html.Div(

            [

                card("Revenue", f"₹ {revenue:,.2f}"),
                card("EBITDA", f"₹ {ebitda:,.2f}"),
                card("Gross Profit", f"₹ {gross_profit:,.2f}"),
                card("FCFF", f"₹ {fcff:,.2f}"),

                card("Beta", f"{get_beta():.2f}"),
                card("WACC", f"{get_wacc()*100:.2f}%"),
                card("Enterprise Value", f"₹ {get_enterprise_value():,.0f}"),
                card("Equity Value", f"₹ {get_equity_value():,.0f}"),
                card("Intrinsic Value", f"₹ {get_intrinsic_value():.2f}"),

            ],

            style={

                "display": "grid",
                "gridTemplateColumns": "repeat(3,1fr)",
                "gap": "20px",
                "marginBottom": "35px",

            },

        ),

        html.Div(

            [

                dcc.Graph(
                    figure=create_chart(
                        "Sales",
                        "Revenue Trend",
                    )
                ),

                dcc.Graph(
                    figure=create_chart(
                        "EBITDA",
                        "EBITDA Trend",
                    )
                ),

                dcc.Graph(
                    figure=create_chart(
                        "Gross Profit",
                        "Gross Profit Trend",
                    )
                ),

                dcc.Graph(
                    figure=create_chart(
                        "FCFF",
                        "FCFF Forecast",
                    )
                ),

            ],

            style={

                "display": "grid",
                "gridTemplateColumns": "1fr 1fr",
                "gap": "25px",

            },

        ),

    ],

)

if __name__ == "__main__":
    app.run(debug=True)