import pandas as pd

FILE = "dcf_Avenue_Supermartf1.xlsx"


def load_historical_fs():

    df = pd.read_excel(
        FILE,
        sheet_name="HistoricalFS",
        header=None
    )

    headers = df.iloc[2].tolist()

    data = df.iloc[5:].copy()

    data.columns = headers

    data.rename(columns={"Years": "Metric"}, inplace=True)

    data = data.dropna(subset=["Metric"])

    data["Metric"] = data["Metric"].astype(str).str.strip()

    data = data.reset_index(drop=True)

    return data


historical_fs = load_historical_fs()


def get_metric(metric_name):

    metric_name = metric_name.strip().lower()

    row = historical_fs[
        historical_fs["Metric"].str.lower() == metric_name
    ]

    if row.empty:
        return None

    return row.iloc[0]


def get_years():

    years = historical_fs.columns[2:]

    formatted_years = []

    for year in years:

        if hasattr(year, "year"):
            formatted_years.append(str(year.year))
        else:
            formatted_years.append(str(year))

    return formatted_years


def get_values(metric_name):

    row = get_metric(metric_name)

    if row is None:
        return []

    values = pd.to_numeric(
        row.iloc[2:],
        errors="coerce"
    )

    return values.tolist()


if __name__ == "__main__":

    print("Available Years:")
    print(get_years())

    print("\nSales Row:")
    print(get_metric("Sales"))

    print("\nSales Values:")
    print(get_values("Sales"))