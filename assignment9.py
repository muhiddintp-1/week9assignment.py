def rainfall_report(raw_data, threshold_str, delimiter):
        """ 
    Processes raw rainfall data for a station and returns a formatted report including these: 
    -Station name
    -Total number of readings
    -Best(minimum) rainfall value
    -Worst(maximum) rainfall value
    -Number of readings above the threshold
    -All readings joined by the given delimeter
    """
    cleaned = raw_data.strip().split()
    formatted = " ".join(cleaned)
    raw_parts = formatted.split("|")
    parts = []
    for part in raw_parts:
        parts.append(part.strip())
    station = parts[0]
    raw_readings = parts[1:]                 
    readings = []
    for reading in raw_readings:
        readings.append(float(reading))
    count = len(readings)
    sorted_readings = readings.copy()         
    sorted_readings.sort()
    best  = sorted_readings[0]
    worst = sorted_readings[-1]
    threshold = float(threshold_str)
    heavy_days = 0
    for r in readings:
        if r > threshold:
            heavy_days += 1
    str_readings = []
    for r in readings:
        str_readings.append(str(r))
    readings_joined = delimiter.join(str_readings)
    return (f"Station: {station}\nCount: {count}\nBest: {best}\nWorst: {worst}\nOver {threshold_str}: {heavy_days}\nReadings: {readings_joined}")
print(rainfall_report(
    "  Tashkent North  |  8.5  |  12.3  |  5.0  |  18.7  |  3.2  ",
    "10.0", " | "
))
print(rainfall_report(
    "  Namangan East  |  22.1  |  9.8  |  14.5  |  7.3  ",
    "12.0", ", "
))
