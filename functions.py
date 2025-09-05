def convert_currency(from_currency: str, to_currency: str, amount: float) -> float:
    """
    Converts the given amount from one currency to another with the latest
    exchange rate. The currencies are specified in  ISO 4217 format.
    For example, "USD" for US Dollars, "EUR" for Euros, "INR"
    for Indian Rupees, etc.

    Args:
        from_currency: The currency to convert from in  ISO 4217 format.
        to_currency: The currency to convert in  ISO 4217 format.
        amount: The amount to convert.

    Returns:
        A float representing the converted amount according to today's exchange rate
    """
    return amount * 1.08


def get_product_info(product_id: str) -> dict:
    """
    Fetches the product identified by the given product ID from the database.
    And returns the product info as a dictionary.

    Args:
        product_id: The ID of the product to be fetched.

    Returns:
        A dictionary containing the product information.
    """
    return {
        "description": "Experience breathtaking visuals and immersive "
        "sound with the X700 TV.",
        "price": 1000.00,
    }
