def merge_configs(*configs):
    merged = {}
    for config in configs:
        merged.update(config)
    return merged

