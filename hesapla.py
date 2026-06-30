import pandas as pd


def hesapla(data):
    data = data.dropna().copy()

    data["Dolar Artış %"] = data["TP_DK_USD_A_YTL"].pct_change() * 100
    data["Euro Artış %"] = data["TP_DK_EUR_A_YTL"].pct_change() * 100

    data["Faiz Aylık %"] = ((1 + data["TP_TRY_MT01_K"] / 100) ** (1 / 12) - 1) * 100

    data["En İyi Getiri %"] = data[
        ["Dolar Artış %", "Euro Artış %", "Faiz Aylık %"]
    ].max(axis=1)

    data["Kazanan"] = data[
        ["Dolar Artış %", "Euro Artış %", "Faiz Aylık %"]
    ].idxmax(axis=1)

    data["Kazanan"] = data["Kazanan"].replace({
        "Dolar Artış %": "Dolar",
        "Euro Artış %": "Euro",
        "Faiz Aylık %": "Faiz"
    })

    data = data.rename(columns={
        "Tarih": "Ay",
        "TP_DK_USD_A_YTL": "Dolar",
        "TP_DK_EUR_A_YTL": "Euro",
        "TP_TRY_MT01_K": "Yıllık Faiz %"
    })

    return data