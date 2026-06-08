def validate_symbol(symbol):
    # Very basic validation
    return symbol.isalnum() and len(symbol) > 3