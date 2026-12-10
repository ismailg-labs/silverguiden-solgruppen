from datetime import UTC, datetime, timedelta
from functools import lru_cache

from silver_price import hamta_silverpris


# Cache the silver price
@lru_cache(maxsize=1)
def get_silver_price():
    return hamta_silverpris()


# Save the last update time and price
last_updated = None
saved_price = None

# Cache time is 5 minutes
CACHE_TIME = timedelta(minutes=5)


def get_cached_silver_price():
    global last_updated, saved_price

    current_time = datetime.now(UTC)

    # Check if the cache needs to be updated
    if last_updated is None or current_time - last_updated >= CACHE_TIME:
        get_silver_price.cache_clear()
        new_price = get_silver_price()

        # Save the new price if successful
        if new_price is not None:
            saved_price = new_price
            last_updated = current_time

        else:
            print("Warning: Could not update silver price. Using saved price.")

    # Return the saved price
    return saved_price, last_updated
