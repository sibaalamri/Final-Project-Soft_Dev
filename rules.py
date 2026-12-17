    if not has_consent:
        if hours_since_booking >= 48:
            return "cancelled"
        else:
            return "held"
    return "confirmed"
