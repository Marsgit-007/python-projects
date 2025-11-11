from geopy.geocoders import Nominatim
import pandas

def lat(locale):
    geolocator = Nominatim(user_agent="name")
    address = locale
    location = geolocator.geocode(address)
    return location.latitude


def long(locale):
    geolocator = Nominatim(user_agent="name")
    address = locale
    location = geolocator.geocode(address)

    return location.longitude

