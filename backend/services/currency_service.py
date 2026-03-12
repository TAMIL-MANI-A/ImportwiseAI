import requests
import time

# Cache storage
_cache: dict = {
    "rates": None,
    "fetched_at": None
}

CACHE_DURATION = 900   # 15 minutes


def _fetch_rates():
    """
    Fetch fresh exchange rates from API
    Base currency = USD
    """

    url = "https://open.er-api.com/v6/latest/USD"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    _cache["rates"] = data["rates"]
    _cache["fetched_at"] = time.time()

    return _cache["rates"]


def _get_rates():
    """
    Return cached rates if they are still valid
    Otherwise fetch fresh ones
    """

    if _cache["rates"] and (time.time() - _cache["fetched_at"] < CACHE_DURATION):
        return _cache["rates"]

    return _fetch_rates()


def get_exchange_rate(from_currency: str, to_currency: str = "INR"):
    """
    Returns exchange rate between two currencies
    Uses cross-currency formula if needed
    """

    rates = _get_rates()

    if from_currency == "USD":
        return rates[to_currency]

    usd_to_from = rates[from_currency]
    usd_to_to = rates[to_currency]

    return usd_to_to / usd_to_from


def convert_to_inr(amount: float, currency: str):
    """
    Convert any currency amount into INR
    """

    rate = get_exchange_rate(currency, "INR")

    inr_value = amount * rate

    return {
        "original_amount": amount,
        "currency": currency,
        "rate_used": rate,
        "inr_amount": round(inr_value, 2)
    }


def safe_convert(amount: float, currency: str):
    """
    Safe wrapper so program never crashes
    """

    try:
        return convert_to_inr(amount, currency)
    except Exception as e:
        print("Currency conversion error:", e)
        return {
            "original_amount": amount,
            "currency": currency,
            "rate_used": None,
            "inr_amount": None
        }


if __name__ == "__main__":

    print("Test USD → INR")
    print(safe_convert(45.99, "USD"))

    print("Test EUR → INR")
    print(safe_convert(45.99, "EUR"))

    print("Test GBP → INR")
    print(safe_convert(45.99, "GBP"))