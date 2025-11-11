import PySimpleGUI as sg  # Part 1 - The import
from PySimpleGUI import *
from geopy.geocoders import Nominatim

sg.theme("Dark Blue 9")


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


def country(Latitude, Longitude):
    geolocator = Nominatim(user_agent="name")
    location = geolocator.reverse(str(Latitude) + "," + str(Longitude))
    address = location.raw["address"]
    country = address.get("country", "")
    return country


def Locator():
    layout = [
        [(sg.Text("Enter in an address to get latitude, longitude and Country", size=[50, 1]))],
        [sg.Output(size=[80, 1])],
        [
            sg.Input(size=(70, 5)),
            sg.Button("SEND", button_color=(sg.YELLOWS[0], sg.BLUES[0])),
            sg.Button("EXIT", button_color=(sg.YELLOWS[0], sg.GREENS[0])),
        ],
    ]

    window = sg.Window("Locator", layout, default_element_size=(30, 2))

    # ---===--- Loop taking in user input and using it to query HowDoI web oracle --- #
    while True:
        event, values = window.read()
        if event == "SEND":
            address = values[0]
            latit = int(lat(address))
            longit = int(long(address))
            b = country(latit, longit)
            a = ":  Latitude :" + str(latit) + "    Longitude :" + str(longit)
            print(address + a + "  " + b)
        else:
            break
    window.close()


Locator()