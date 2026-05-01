def merge_inventories(dict_one, dict_two):
    merged = dict(dict_one)
    for key, value in dict_two.items():
        merged[key] = merged.get(key, 0) + value
    return merged

