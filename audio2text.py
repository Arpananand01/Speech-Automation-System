import speech_recognition as sr
import webbrowser
import os
import pyttsx3
import datetime
import wikipedia          




WAKE_WORD = "pc"       
ASSISTANT_NAME = "pc"  

apps = {
    "chrome"      : r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "notepad"     : "notepad.exe",
    "calculator"  : "calc.exe",
    "vscode"      : r"C:\Users\YourName\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "vlc"         : r"C:\Program Files\VideoLAN\VLC\vlc.exe",
}


def speak(text):
    print(f"[{ASSISTANT_NAME}]: {text}")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 160)       
        engine.setProperty('volume', 1.0)
        engine.say(text)
        engine.runAndWait()
    except KeyboardInterrupt:
        engine.stop()
        print("\n[Keyboard interrupt...]")

def take_command():
    with sr.Microphone() as source:
        print("\n[Listening...]")
        r = sr.Recognizer()

        r.adjust_for_ambient_noise(source)  

        try:
            audio = r.listen(source)
           
        except sr.WaitTimeoutError:
            print("[Timeout — no speech detected]")
            return ""

        try:
            command = r.recognize_google(audio)
            command = command.lower()             # always lowercase
            print(f"[You said]: {command}")
            return command                        

        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Network error. Please check your connection.")
            return ""


def open_app(app_name):
    if app_name in apps:
        os.startfile(apps[app_name])
        speak(f"Opening {app_name}")
        return True
    speak(f"I don't have {app_name} in my app list.")
    return False


def open_web(site):
    url = f"https://www.{site}.com"
    webbrowser.open(url)

def process_command(command):

    # ── OPEN APP OR WEBSITE ──────────────
    if command.startswith("open"):
        target = command.replace("open", "").strip()
        opened = open_app(target)
        if not opened:
            open_web(target)

    # ── TIME ───
    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}")

    # ── DATE ───
    elif "date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {today}")

    # ── WIKIPEDIA SEARCH 
    elif "who is" in command or "what is" in command:
        query = command.replace("who is", "").replace("what is", "").strip()
        try:
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)

        except: 
            print("error")
            

    # ── PLAY ON YOUTUBE 
    elif "play" in command:
        song = command.replace("play", "").strip()
        peak(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)


    # ── EXIT ───
    elif "stop" in command or "exit" in command or "goodbye" in command:
        speak("Goodbye! Have a productive day.")
        exit()

    # ── UNKNOWN 
    else:
        speak(f"I heard '{command}' but I don't know how to do that yet.")


r = sr.Recognizer()

if __name__ == "__main__":
    speak(f"{ASSISTANT_NAME} is online. Say '{WAKE_WORD}' to wake me up.")

    while True:
        command = take_command()

        if not command:          # empty string = nothing heard, just loop again
            continue

        if WAKE_WORD in command:                  
            speak("Yes, how can I help you?")
            command = take_command()
            if command:
                process_command(command)