import pyttsx3
import time

voice_id = (
    "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0"
)



words = ["Perpetrator","Victim","Punishment","Flashback","Flashforward","Levels","Proxemics","Gait","Accent","Pitch"]


def say(words, speed=150):
    converter = pyttsx3.init()
    converter.setProperty("voice", voice_id)
    converter.runAndWait()
    converter.setProperty("rate", speed)
    converter.setProperty("volume", 0.7)
    converter.say(words)
    converter.runAndWait()


score = 0

for word in words:
    say(word)
    a = input(": ")
    a = str(a)
    if a.lower().strip() == word.lower():
        score += 1
        print("correct")
    else:
        print("incorrect")
    time.sleep(1)

print(str(score)+"/10")