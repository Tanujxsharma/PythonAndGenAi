def normalize_product_ids(product_ids):
    normalized = []
    for product_id in product_ids:
        formatted = product_id.replace("_", "-").upper()
        normalized.append(formatted)
    return normalized

