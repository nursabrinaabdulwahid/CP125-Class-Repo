# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station (stations):
    for i in range (len(stations)):
        if stations == stations[i]:
            return stations[i]
        else:
            return -1

def count_stops(station_start, station_end):
    find_station(station_start,station_end)
    

