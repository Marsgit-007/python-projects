from playsound import playsound
import PySimpleGUI as sg  # Part 1 - The import
from PySimpleGUI import *
import time

sound_dict = {
    "a": "a.wav",
    "b": "b.wav",
    "c": "c.wav",
    "d": "d.wav",
    "e": "e.wav",
    "f": "f.wav",
    "g": "g.wav",
    "h": "h.wav",
    "i": "i.wav",
    "j": "j.wav",
    "k": "k.wav",
    "l": "l.wav",
    "m": "m.wav",
    "n": "n.wav",
    "o": "o.wav",
    "p": "p.wav",
    "q": "q.wav",
    "r": "r.wav",
    "s": "s.wav",
    "t": "t.wav",
    "u": "u.wav",
    "v": "v.wav",
    "w": "w.wav",
    "x": "x.wav",
    "y": "y.wav",
    "z": "z.wav",
    "1": "1.wav",
    "2": "2.wav",
    "3": "3.wav",
    "4": "4.wav",
    "5": "5.wav",
    "6": "6.wav",
    "7": "7.wav",
    "8": "8.wav",
    "9": "9.wav",
    "0": "0.wav",
}

sg.theme("Dark Blue 9")

layout = [
    [
        (
            sg.Text(
                "Enter words to play them as morse code",
                size=[50, 1],
            )
        )
    ],
    [
        sg.Input(size=(70, 5)),
        sg.Button("SUBMIT", button_color=(sg.YELLOWS[0], sg.BLUES[0])),
    ],
]

window = sg.Window("Locator", layout, default_element_size=(30, 2))

# ---===--- Loop taking in user input and using it to query HowDoI web oracle --- #
while True:
    event, values = window.read()
    if event == "SUBMIT":
        a = values[0]
        a = a.lower()
        a = a.replace(" ", "")
        v = []
        for i in range(len(a)):
            v.append(a[i])  
        for letter in v:
            file = sound_dict.get(letter)
            playsound(file)
            time.sleep(0.5)
    else:
        break
window.close()