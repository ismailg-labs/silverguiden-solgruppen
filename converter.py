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


def calculate_collector_value(metal_value, coin_year):
    current_year = date.today().year

    age = current_year - coin_year
    age_bonus = age * 10
    collector_value = metal_value + age_bonus
    return collector_value


# Sprint 4
# Calculate metal value
# Metal value = Silver weight (g) * Silver price (kr/g)
# Silver weight for 1 Riksdaler: 24.83 g
# Silver price: 16.86 kr/g


def calculate_metal_value(silver_weight, silver_price_per_gram):

    # Calculate the metal value using silver weight and silver price
    metal_value = silver_weight * silver_price_per_gram

    # Round the result to two decimal places (Swedish kronor)
    return round(metal_value, 2)
