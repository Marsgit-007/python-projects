import pyttsx3
import PySimpleGUI as sg
from PySimpleGUI import *

voice_id = (
    "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0"
)


def say_save(words, format, speed=150):
    converter = pyttsx3.init()
    converter.setProperty("voice", voice_id)
    converter.runAndWait()
    converter.setProperty("rate", speed)
    converter.setProperty("volume", 0.7)
    converter.say(words)
    converter.save_to_file(str(words), "recording"+str(format[0]))
    converter.runAndWait()


def say(words, speed=150):
    converter = pyttsx3.init()
    converter.setProperty("voice", voice_id)
    converter.runAndWait()
    converter.setProperty("rate", speed)
    converter.setProperty("volume", 0.7)
    converter.say(words)
    converter.runAndWait()


sg.theme("Dark Blue 4")

layout = [
    [
        (
            sg.Text(
                "Enter text to generate speech !",
                size=[50, 1],
            )
        )
    ],
    [
        sg.Output(size=[80, 1], key="out"),
        sg.Text("Speed", text_color="light green", pad=((195, 0), (90, 0))),
    ],
    [
        sg.Input(size=(70, 5)),
        sg.Button("SUBMIT", button_color=(sg.YELLOWS[0], sg.BLUES[0])),
        sg.Checkbox("SAVE", key="save", text_color="#FE9F03", checkbox_color="#C6CBEF"),
        sg.Listbox([".mp3", ".wav"], default_values = ".mp3", key = "format", size=(6,1)),
        sg.Slider(
            range=(50, 250),
            orientation="h",
            default_value=150,
            key="speed",
            text_color="light green",
            background_color="#494CA2",
            trough_color="#5A5DC8",
        ),
    ],
]

window = sg.Window("Text to speech", layout, default_element_size=(30, 2))


while True:
    event, values = window.read()
    a = values[0]
    if event == "SUBMIT":
        window["out"].update("")
        if int(values.get("speed")) == 150:
            if values.get("save") == True:
                print(a)
                say_save(a,values.get("format"))
            else:
                print(a)
                say(a)
        elif int(values.get("speed")) != 150:
            slider_speed = int(values.get("speed"))
            if values.get("save") == True:
                print(a)
                say_save(a,values.get("format"), speed=slider_speed)
            else:
                print(a)
                say(a, speed=slider_speed)
    else:
        break
window.close()