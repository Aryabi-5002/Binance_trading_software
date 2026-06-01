import os

from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

if not API_KEY or not API_SECRET:
    raise ValueError(
        "API credentials missing in .env"
    )

client = Client(
    API_KEY,
    API_SECRET,
    testnet=True
)

client.FUTURES_URL = (
    "https://testnet.binancefuture.com/fapi"
)