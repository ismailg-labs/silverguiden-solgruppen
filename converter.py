# Coin values for the Swedish coin system of 1525.

coins = {
    "Penning": 1,
    "Fyrk": 6,
    "Örtug": 8,
    "Öre": 24,
    "Ferding": 48,
    "Mark": 192,
    "Daler": 768,
    "Skilling": 16
}

print(coins)

# Converts between different Swedish coins using penningar as the common unit.

def convert(amount, from_coin, to_coin):
    # Check that both coins exist
    if from_coin not in coins:
        raise ValueError("Invalid starting coin")

    if to_coin not in coins:
        raise ValueError("Invalid target coin")

    # Convert the amount into penningar
    penningar = amount * coins[from_coin]

    # Convert penningar into the target coin
    result = penningar / coins[to_coin]

    return result