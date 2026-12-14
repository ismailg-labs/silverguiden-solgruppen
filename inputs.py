import math
from datetime import datetime

from converter import (
    calculate_age_premium,
    calculate_collector_value,  # Sprint 4: (metal_value, age_premium) -> kr
    calculate_metal_value,  # Sprint 4: (silver_weight, silver_price_per_gram) -> kr
    calculate_silver_weight,  # Sprint 3: ({"Mark": 2}) -> gram
    coins,
    convert,
)

MIN_YEAR = 1500  # äldsta årtal vi godkänner


def read_silver_price(price):
    """NYTT Sprint 5: kollar priset från hamta_silverpris(). Returnerar (silverpris, fel)."""
    if price is None:
        return None, "Could not fetch the silver price, please try again later"

    try:
        price = float(price)
    except (ValueError, TypeError):
        return None, "Invalid silver price received"

    if not math.isfinite(price) or price <= 0:
        return None, "Invalid silver price received"

    return price, None


def read_year(raw_year, coin_name):
    """Returnerar (årtal, fel)."""
    raw_year = (raw_year or "").strip()
    this_year = datetime.now().astimezone().year

    if raw_year == "":
        return None, f"Invalid input, please enter the year of {coin_name}"

    try:
        year = int(raw_year)
    except ValueError:
        return None, f"Invalid input, the year of {coin_name} must be a whole number"

    if year < MIN_YEAR or year > this_year:
        return (
            None,
            f"Invalid input, the year of {coin_name} must be between {MIN_YEAR} and {this_year}",
        )

    return year, None


def value_coin(coin, amount, silver_price, year):
    """Värderar ETT mynt. Returnerar (metallvärde, ålderspåslag, samlarvärde) i kronor."""
    silver_weight = calculate_silver_weight({coin: amount})
    metal_value = calculate_metal_value(silver_weight, silver_price)
    age_premium = calculate_age_premium(year, datetime.now().astimezone().year) * amount
    collector_value = calculate_collector_value(metal_value, age_premium)
    return metal_value, age_premium, collector_value


# ---------- Huvudfunktionen ----------


def coin_input(form_data, silver_price=None):
    results = None  # List with results
    error = None
    input_amount = None  # Amount of coins the user applies
    input_denomination = None  # Value user choose
    silver_weight = None
    valuation = None  # NYTT Sprint 4: {"metal_value", "age_premium", "collector_value"}

    raw_amount = (
        form_data.get("amount", "").strip().replace(",", ".")
    )  # Get text from "amount"
    from_coin = form_data.get("from_coin")  # Get drop-down menu the user choosed

    raw_amount_2 = form_data.get("amount_2", "").strip().replace(",", ".")
    from_coin_2 = form_data.get("from_coin_2")

    # NYTT Sprint 4: silver price and the coins' years
    raw_year = form_data.get("year", "")
    raw_year_2 = form_data.get("year_2", "")

    if from_coin not in coins:
        error = "Invalid input, please choose a valid coin"
        return (
            results,
            error,
            input_amount,
            input_denomination,
            silver_weight,
            valuation,
        )

    try:
        amount = float(raw_amount)

        if not math.isfinite(amount):
            error = "Invalid input, amount must be a number"
        elif amount < 0:
            error = "Invalid input, amount can not be under 0"
        else:
            total_penningar = convert(amount, from_coin, "Penning")
            amount_2 = None

            if raw_amount_2:
                amount_2 = float(raw_amount_2)

                if from_coin_2 not in coins:
                    error = "Invalid input, please choose a valid coin"
                    return (
                        results,
                        error,
                        input_amount,
                        input_denomination,
                        silver_weight,
                        valuation,
                    )

                if not math.isfinite(amount_2):
                    error = "Invalid input, amount must be a number"
                    return (
                        results,
                        error,
                        input_amount,
                        input_denomination,
                        silver_weight,
                        valuation,
                    )

                if amount_2 < 0:
                    error = "Invalid input, amount can not be under 0"
                    return (
                        results,
                        error,
                        input_amount,
                        input_denomination,
                        silver_weight,
                        valuation,
                    )

                second_penningar = convert(amount_2, from_coin_2, "Penning")
                total_penningar += second_penningar

            if not math.isfinite(total_penningar):
                error = "Invalid input, amount is too large"
                return (
                    results,
                    error,
                    input_amount,
                    input_denomination,
                    silver_weight,
                    valuation,
                )

            # NYTT Sprint 5: only value the coins if the user has entered a year.
            # A plain conversion works as before, even without internet.
            wants_valuation = bool(raw_year.strip() or raw_year_2.strip())

            if wants_valuation:
                year, error = read_year(raw_year, from_coin)
                if error:
                    return (
                        results,
                        error,
                        input_amount,
                        input_denomination,
                        silver_weight,
                        valuation,
                    )

                if amount_2 is not None:
                    year_2, error = read_year(raw_year_2, from_coin_2)
                    if error:
                        return (
                            results,
                            error,
                            input_amount,
                            input_denomination,
                            silver_weight,
                            valuation,
                        )

            results = []
            for target_coin in coins:
                value = convert(total_penningar, "Penning", target_coin)
                value = int(value) if value.is_integer() else value
                results.append((target_coin, value))

            # Silver weight per coin, then summed (works even if both coins are the same kind)
            silver_weight = calculate_silver_weight({from_coin: amount})
            if amount_2 is not None:
                silver_weight += calculate_silver_weight({from_coin_2: amount_2})

            # NYTT Sprint 4: valuation – each coin with its own year, then summed
            if wants_valuation:
                silver_price, error = read_silver_price(silver_price)
                if error:
                    return (
                        results,
                        error,
                        input_amount,
                        input_denomination,
                        silver_weight,
                        valuation,
                    )

                metal_value, age_premium, collector_value = value_coin(
                    from_coin, amount, silver_price, year
                )

                if amount_2 is not None:
                    _, premium_2, _ = value_coin(
                        from_coin_2, amount_2, silver_price, year_2
                    )
                    metal_value = calculate_metal_value(silver_weight, silver_price)
                    age_premium += premium_2
                    collector_value = calculate_collector_value(
                        metal_value, age_premium
                    )
                if not all(
                    math.isfinite(value)
                    for value in (metal_value, age_premium, collector_value)
                ):
                    error = "Invalid input, valuation is too large"
                    return (
                        results,
                        error,
                        input_amount,
                        input_denomination,
                        silver_weight,
                        valuation,
                    )

                valuation = {
                    "silver_price": round(silver_price, 2),  # Sprint 5
                    "metal_value": round(metal_value, 2),
                    "age_premium": round(age_premium, 2),
                    "collector_value": round(collector_value, 2),
                }

            input_amount = int(amount) if amount.is_integer() else amount
            input_denomination = from_coin

    except ValueError:
        error = "Invalid input, amount must be a number"

    return results, error, input_amount, input_denomination, silver_weight, valuation
