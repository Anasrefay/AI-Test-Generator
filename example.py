def calculate_discount(price, discount_percent):
    """
    Calculates the final price after a discount.
    Expects price and discount_percent to be numbers.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100")
        
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount