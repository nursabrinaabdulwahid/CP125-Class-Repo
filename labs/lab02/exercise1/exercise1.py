# Lab 02 Exercise 1: Mall Parking

import math

def time_to_minutes (hour, minute):
    total = hour * 60 + minute
    return total

def calculate_parking_fee (total):
    if total <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((total - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
    return fee