import math
from datetime import datetime, timedelta

import requests

URL = "https://www.libertysilver.se/diagram/data"

CACHE_TID = timedelta(minutes=15)

# Sparat silverpris och tidpunkt för senaste hämtningen
_silverpris_cache = None
_senast_hamtad = None


def hamta_silverpris():
    global _silverpris_cache, _senast_hamtad

    # Kontrollera om det finns ett giltigt pris i cachen
    if (
        _silverpris_cache is not None
        and _senast_hamtad is not None
        and datetime.now() - _senast_hamtad < CACHE_TID
    ):
        return _silverpris_cache

    data = {"fromIndex": "XAG", "toIndex": "SEK", "period": "DAY_1", "weightUnit": "g"}

    try:
        response = requests.post(URL, data=data, timeout=10)
        response.raise_for_status()

        result = response.json()

        if not isinstance(result, dict):
            raise ValueError("Invalid response format.")  # noqa: TRY004

        if result.get("success") is not True:
            raise ValueError("Hämtningen misslyckades.")

        if result.get("error") is True:
            raise ValueError("Fel i prisinformationen.")

        data_series = result.get("dataSeries")

        if not data_series:
            raise ValueError("Ingen prisdata hittades.")

        silverpris = float(data_series[-1]["v"])

        if not math.isfinite(silverpris) or silverpris <= 0:
            raise ValueError("Ogiltigt silverpris.")

        # Spara priset och tidsstämpeln
        _silverpris_cache = silverpris
        _senast_hamtad = datetime.now()

        return silverpris

    except requests.exceptions.RequestException:
        print("Kunde inte ansluta till Liberty Silver.")
        return None

    except (ValueError, KeyError, TypeError, IndexError):
        print("Kunde inte läsa silverpriset.")
        return None


def hamta_senast_hamtad():
    """Returnerar tidpunkten då silverpriset senast hämtades."""
    return _senast_hamtad


def rensa_silverpris_cache():
    """Rensar cachen. Används även i tester."""
    global _silverpris_cache, _senast_hamtad
    _silverpris_cache = None
    _senast_hamtad = None


if __name__ == "__main__":
    pris = hamta_silverpris()

    if pris is not None:
        print(f"Aktuellt silverpris: {pris:.2f} kr/gram")
        print(f"Senast hämtat: {hamta_senast_hamtad()}")
