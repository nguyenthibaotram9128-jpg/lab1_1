def calculate_discount(total_before, current_order):
    total_after = total_before + current_order
    if total_after >= 50000000:
        return 0.1
    return 0