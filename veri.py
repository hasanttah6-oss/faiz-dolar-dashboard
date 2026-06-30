import os
from dotenv import load_dotenv
from evds import evdsAPI
from config import (
    USD_SERIES,
    EURO_SERIES,
    FAIZ_SERIES,
    START_DATE,
    END_DATE
)

load_dotenv()

def veri_cek():
    api_key = os.getenv("EVDS_API_KEY")

    if not api_key:
        raise ValueError("EVDS_API_KEY bulunamadı.")

    evds = evdsAPI(api_key)

    data = evds.get_data(
    [
        USD_SERIES,
        EURO_SERIES,
        FAIZ_SERIES
    ],
    startdate=START_DATE,
    enddate=END_DATE
)

    return data