def format_message(message):
    """Print message surrounded by 40 hyphens on both sides."""
    formatted = f"{'-' * 40}{message}{'-' * 40}"
    print(formatted)
    return formatted

