import pandas as pd

FILE = "dcf_Avenue_Supermartf1.xlsx"


def read_sheet(sheet):
    return pd.read_excel(
        FILE,
        sheet_name=sheet,
        header=None
    )


def find_value(sheet, keyword):

    df = read_sheet(sheet)

    keyword = keyword.lower().strip()

    for i in range(df.shape[0]):
        for j in range(df.shape[1]):

            cell = str(df.iat[i, j]).lower().strip()

            if cell == keyword:

                for col in range(j + 1, df.shape[1]):

                    value = df.iat[i, col]

                    if pd.notna(value):
                        return value

    return None


def get_beta():
    return find_value("WACC", "Levered Beta 4")


def get_wacc():
    return find_value("DCF", "WACC")


def get_enterprise_value():
    return find_value("DCF", "Value of Operating Assests")


def get_equity_value():
    return find_value("DCF", "Value of Equity")


def get_intrinsic_value():
    return find_value("DCF", "Equity Value per Share")


def get_fcff():

    df = read_sheet("DCF")

    for i in range(df.shape[0]):

        cell = str(df.iat[i, 1]).strip().lower()

        if cell == "free cash flow to firm(fcff)":

            values = []

            for col in range(3, df.shape[1]):

                value = pd.to_numeric(df.iat[i, col], errors="coerce")

                if pd.notna(value):
                    values.append(value)

            return values

    return []


if __name__ == "__main__":

    print("Beta :", get_beta())
    print("WACC :", get_wacc())
    print("Enterprise Value :", get_enterprise_value())
    print("Equity Value :", get_equity_value())
    print("Intrinsic Value :", get_intrinsic_value())
    print("FCFF :", get_fcff())