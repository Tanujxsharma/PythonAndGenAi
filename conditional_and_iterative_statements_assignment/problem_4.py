def below_target_days(production_units, target=100):
    results = []
    for index, units in enumerate(production_units, start=1):
        if units < target:
            message = f"Day {index}: {units} units (below target)"
            print(message)
            results.append(message)
    return results

