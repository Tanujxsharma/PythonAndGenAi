def load_config(config, key, default_value=None):
    """Return config[key] if present, otherwise default_value."""
    return config.get(key, default_value)

