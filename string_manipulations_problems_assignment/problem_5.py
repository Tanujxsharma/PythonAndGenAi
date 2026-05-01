def format_error_report(raw_log):
    lines = []
    for line in raw_log.splitlines():
        cleaned = line.strip()
        if not cleaned:
            continue
        upper_line = cleaned.upper()
        if upper_line.startswith("ERROR"):
            parts = cleaned.split(":", 1)
            line_part = parts[0].replace("line", "line ")
            message = parts[1].strip() if len(parts) > 1 else ""
            lines.append(f"Error: {line_part.split('line')[-1].strip()} - {message}")
        elif upper_line.startswith("WARNING"):
            parts = cleaned.split(":", 1)
            line_part = parts[0].replace("line", "line ")
            message = parts[1].strip() if len(parts) > 1 else ""
            lines.append(f"Warning: {line_part.split('line')[-1].strip()} - {message}")
        else:
            lines.append(cleaned)
    return "\n".join(lines)

