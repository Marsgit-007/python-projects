import PySimpleGUI as sg  # Part 1 - The import
from PySimpleGUI import *
from geopy.geocoders import Nominatim
import webbrowser


sg.theme("Dark Blue 9")


latit = None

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
        [(sg.Text("Enter in an address to get latitude, longitude and Country", size=[50, 1], key="b"))],
        [sg.Output(size=[80, 1], key="out")],
        [
            sg.Input(size=(70, 5)),
            sg.Button("SEND", button_color=(sg.YELLOWS[0], sg.BLUES[0])),
            sg.Button("EXIT", button_color=(sg.YELLOWS[0], sg.GREENS[0])),
            sg.Button("MAP", button_color=(sg.YELLOWS[0], sg.PURPLES[0]), visible=False, key = "c",)
        ],
    ]

    window = sg.Window("Locator", layout, default_element_size=(30, 2))

    # ---===--- Loop taking in user input and using it to query HowDoI web oracle --- #
    while True:
        event, values = window.read()
        if event == "SEND":
            window["out"].update("")
            address = values[0]
            latit = int(lat(address))
            longit = int(long(address))
            b = country(latit, longit)
            a = ":  Latitude :" + str(latit) + "    Longitude :" + str(longit)
            print(address + a + "  " + b)
            window["c"].update(visible =True)
        elif event == "MAP":
            import folium
            map = folium.Map(location=[latit, longit], zoom_start=6, tiles="Stamen Terrain") 
            folium.Marker(location=[latit, longit]).add_to(map)
            map.save("Map1.html")
            url = 'file:c:\\Marcelino\Python\Python VS\Map gui\Map1.html'
            webbrowser.open(url, new=2) 
        else:
            break
    window.close()


Locator()