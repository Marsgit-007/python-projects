import pyttsx3
import PySimpleGUI as sg
from PySimpleGUI import *


voice_id = (
    "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0"
)


def say_save(words):
    converter = pyttsx3.init()
    converter.setProperty("voice", voice_id)
    converter.runAndWait()
    converter.setProperty("rate", 150)
    converter.setProperty("volume", 0.7)
    converter.say(words)
    converter.save_to_file(str(words), "test.mp3")
    converter.runAndWait()


def say(words):
    converter = pyttsx3.init()
    converter.setProperty("voice", voice_id)
    converter.runAndWait()
    converter.setProperty("rate", 150)
    converter.setProperty("volume", 0.7)
    converter.say(words)
    converter.runAndWait()


sg.theme("Dark Blue 9")

layout = [
    [
        (
            sg.Text(
                "Enter file location to read file",
                size=[50, 1],
            )
        )
    ],
    [sg.Output(size=(60, 10), key="out")],
    [
        sg.Input(size=(70, 5)), sg.FileBrowse(),
        sg.Button("READ FILE", button_color=(sg.YELLOWS[0], sg.BLUES[0])),
        sg.Checkbox("SAVE", key="save"),
    ],
]

window = sg.Window("Text to speech", layout, default_element_size=(30, 2))


while True:
    event, values = window.read()
    file_location = values[0]
    if event == "READ FILE":
        window["out"].update("")
        if values.get("save") == False:
            fs = open(file_location , 'r')
            word = fs.read()
            print(word)
            say(word)
        elif values.get("save") == True:
            fs = open(file_location , 'r')
            word = fs.read()
            say_save(word)
    else:
        break
window.close()
