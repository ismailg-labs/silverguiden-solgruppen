import math
from datetime import UTC, datetime

import pytest
import requests

URL = "https://www.libertysilver.se/diagram/data"

def hamta_silverpris():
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

        return silverpris

    except requests.exceptions.RequestException:
        print("Kunde inte ansluta till Liberty Silver.")
        return None

    except (ValueError, KeyError, TypeError, IndexError):
        print("Kunde inte läsa silverpriset.")
        return None


if __name__ == "__main__":
    pris = hamta_silverpris()

    if pris is not None:
        print(f"Aktuellt silverpris: {pris:.2f} kr/gram")
