import math
from datetime import date

# Coin values for the Swedish coin system of 1525.

coins = {
    # Coin values for the Swedish coin system - Year: 1525
    # All coin values are measured in Penningar.
    # Penning is the smallest coin and is used for conversions.
    "Penning": 1,
    "Fyrk": 6,
    "Örtug": 8,
    "Öre": 24,
    "Ferding": 48,
    "Mark": 192,
    "Daler": 768,
    # Coin value for the Swedish coin system - Year: 1790
    # 1 Skilling = 16 Penningar
    "Skilling": 16,
}


# Silver content in grams per Daler
SILVER_PER_DALER = 24.83

# Converts between different Swedish coins using penningar as the common unit.


def convert(amount, from_coin, to_coin):
    # Check that both coins exist
    if from_coin not in coins:
        raise ValueError("Invalid starting coin")

    if to_coin not in coins:
        raise ValueError("Invalid target coin")

    # Check the amount is a valid positive number
    try:
        amount = float(amount)

    except (ValueError, TypeError):
        raise ValueError("Please enter a valid number")

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    # Convert the amount into penningar
    penningar = amount * coins[from_coin]

    # Convert penningar into the target coin
    converter_result = penningar / coins[to_coin]

    return converter_result


# Sprint 2: Calculate combinations of coins
def calculate_coin_total(coin_amounts):

    total_penningar = 0

    # Calculate the total value in penningar
    for coin, amount in coin_amounts.items():
        if coin not in coins:
            raise ValueError(f"Invalid coin: {coin}")

        try:
            amount = float(amount)

        except (ValueError, TypeError):
            raise ValueError("Please enter a valid number")

        if amount < 0:
            raise ValueError("Amount cannot be negative")

        # Add the value of each coin to the total.
        total_penningar += amount * coins[coin]

    # Show the total in different coins
    total_converter_result = {
        "Penningar": total_penningar,
        "Daler": total_penningar / coins["Daler"],
        "Mark": total_penningar / coins["Mark"],
        "Öre": total_penningar / coins["Öre"],
        "Skilling": total_penningar / coins["Skilling"],
    }

    return total_converter_result


# Sprint 3: Calculate silver weight of coins
def calculate_silver_weight(coin_amounts):
    total_penningar = calculate_coin_total(coin_amounts)["Penningar"]

    silver_weight = (
        total_penningar / coins["Daler"]
    ) * SILVER_PER_DALER

    return silver_weight


# Sprint 4
# Calculate metal value
# Metal value = Silver weight (g) * Silver price (kr/g)
# Silver weight for 1 Riksdaler: 24.83 g


# Sprint 4: Calculate metal value
def calculate_metal_value(silver_weight, silver_price):
    try:
        silver_weight = float(silver_weight)
        silver_price = float(silver_price)
    except (ValueError, TypeError):
        raise ValueError("Silver weight and price must be valid numbers")

    if not math.isfinite(silver_weight) or not math.isfinite(silver_price):
        raise ValueError("Values must be finite numbers")

    if silver_weight < 0 or silver_price < 0:
        raise ValueError("Values cannot be negative")

    return round(silver_weight * silver_price, 2)


# Sprint 4: Calculate age premium
def calculate_age_premium(mint_year, current_year):
    try:
        mint_year = int(mint_year)
        current_year = int(current_year)
    except (ValueError, TypeError):
        raise ValueError("Years must be valid integers")

    if mint_year <= 0 or current_year <= 0:
        raise ValueError("Years must be positive")

    if mint_year > current_year:
        raise ValueError("Mint year cannot be in the future")

    return (current_year - mint_year) * 10


# Sprint 4: Calculate collector value
def calculate_collector_value(metal_value, age_premium):
    try:
        metal_value = float(metal_value)
        age_premium = float(age_premium)
    except (ValueError, TypeError):
        raise ValueError("Values must be valid numbers")

    if not math.isfinite(metal_value) or not math.isfinite(age_premium):
        raise ValueError("Values must be finite numbers")

    if metal_value < 0 or age_premium < 0:
        raise ValueError("Values cannot be negative")

    return round(metal_value + age_premium, 2)



