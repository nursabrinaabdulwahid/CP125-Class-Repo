# Lab 01 Exercise 4: Dynamic Parking Rate
def get_hourly_rate(vehicle_type, hour):

    if vehicle_type == "Electric":
        return (2.0)
    elif vehicle_type == "Hybrid":
        if hour >=7 and <=9:
            return (5.0)
        elif hour >=22 and <=6:
            return (2.0)
    else:
        return (5.0)