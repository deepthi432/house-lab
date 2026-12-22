def predict_price(area: int, bedrooms: int) -> int:
    """Estimate house price from area and bedrooms."""
    return area * 5000 + bedrooms * 200000
