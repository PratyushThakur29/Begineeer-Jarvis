from pydoc import text
import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
import sys
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from openai import OpenAI
from gtts import gTTS
from google import genai

# activate yoour own gemini api key

def AI(command):    
    try:
            response = client.models.generate_content(
                model="gemini-3.6-flash",  # <--- Changed from gemini-2.5-flash-lite
                contents=f"You are a helpful assistant named Kira. Also dont say that u r Kira everytime the user knows who he is talking to. Also u have to be like a cool responsive agent not just a formal one speak in some genz terms and be more humorous/funny and entertaining. Provide a short but informative answer to : {command}. Also if u r not sure of what i say just say in 20 words that i didnt get that just dont halucinate and give results to something that u cant hear clealy bcz it might just be me talking to myslef or someone else",
            )
            return response.text
    except Exception as e:
        print("Gemini API Error:", e)
        return "I am sorry, I ran into an error processing that request."



def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def shutdown_system():
    speak("Shutting down the system")
    os.system("shutdown /s /t 5")  # Windows, 5 sec delay

def restart_system():
    speak("Restarting the system")
    os.system("shutdown /r /t 5")

def sleep_system():
    speak("Putting the system to sleep")
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

def lock_system():
    speak("Locking the system")
    os.system("rundll32.exe user32.dll,LockWorkStation")

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="bc30b419f1114b47afcd9957340751e2",
    client_secret="1e9bb7d3aed5433a90dac126d9112d81",
    redirect_uri="http://127.0.0.1:8888/callback",
    scope="user-modify-playback-state user-read-playback-state"
))

def play_song_on_spotify(song_name):
    try:
        results = sp.search(q=song_name, limit=1, type="track")
        tracks = results.get("tracks", {}).get("items", [])
        if not tracks:
            speak(f"Couldn't find {song_name} on Spotify")
            return

        track_uri = tracks[0]["uri"]
        devices = sp.devices().get("devices", [])
        if not devices:
            speak("No active Spotify device found. Please open Spotify first.")
            return

        device_id = devices[0]["id"]
        sp.start_playback(device_id=device_id, uris=[track_uri])
        speak(f"Playing {tracks[0]['name']} by {tracks[0]['artists'][0]['name']}")
    except Exception as e:
        print("Spotify error:", e)
        speak("Something went wrong with Spotify.")

recognizer = sr.Recognizer()


def processcomaand(c):
    if "youtube" in c.lower():
        speak("Opening Youtube")
        webbrowser.open("https://www.youtube.com")
    elif "google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "spotify" in c.lower():
        speak("Opening Spotify")
        webbrowser.open("https://open.spotify.com")
    elif "linkedin" in c.lower():
        speak("Opening Linkedin")
        webbrowser.open("https://www.linkedin.com")
    elif "github" in c.lower():
        speak("Opening Github")
        webbrowser.open("https://www.github.com")
    elif "instagram" in c.lower():
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    elif "netflix" in c.lower():
        speak("Opening Netflix")
        webbrowser.open("https://www.netflix.com")
    elif "whatsapp" in c.lower():
        speak("Opening Whatsapp")
        webbrowser.open("https://web.whatsapp.com")
    elif "gemini" in c.lower():
        speak("Opening Gemini")
        webbrowser.open("https://gemini.google.com/app")
    elif "spotify" in c.lower():
        speak("Opening Spotify")
        webbrowser.open("https://open.spotify.com")
    # elif "chat G P T" in c.lower():
    #     speak("Opening ChatGPT")
    #     webbrowser.open("https://chat.openai.com")
    # elif "claude" in c.lower():
    #     speak("Opening Claude")
    #     webbrowser.open("https://claude.ai")
    # elif c.lower().startswith("play"):
    #     song = c.lower().replace("play", "").strip()
    #     speak(f"Playing {song} on Spotify")
    #     webbrowser.open(f"https://open.spotify.com/search/{song}")
    elif "shutdown" in c.lower():
        shutdown_system()
    elif "restart" in c.lower():
        restart_system()
    elif "lock" in c.lower():
        lock_system()
    elif c.lower().startswith("play"):
        song = c.lower().replace("play", "").strip()
        speak(f"Playing {song} on Spotify")
        print(f"Playing {song} on Spotify")
        play_song_on_spotify(song)
    elif "quit" in c.lower() or "exit" in c.lower() or "stop" in c.lower():
        speak("Exiting Jarvis. Goodbye!")
        exit()
    else:
        #Let openai handle the rest of the commands
        output = AI(c)
        print(output)
        speak(output)

if __name__ == "__main__":
    speak("Initializing Jarvis.......")
    while True:
        # Listen for the wake word Jarvis
        # obtain audio from the microphone
        r = sr.Recognizer()

        # recognize speech using Sphinx
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening")
                r.adjust_for_ambient_noise(source, duration=1)
                audio = r.listen(source, timeout = 5, phrase_time_limit = 3)
            word = r.recognize_google(audio)
            print(word)
            if "jarvis" in word.lower():
                speak("Jarvis Started")
                while True:
                    try:
                        with sr.Microphone() as source:
                            print("Lets start!!!")
                            r.adjust_for_ambient_noise(source, duration=1)
                            audio = r.listen(source, timeout = 10 , phrase_time_limit = 10)
                            command = r.recognize_google(audio)
                            processcomaand(command)
                    except Exception as e:
                        print("error; {0}".format(e))
        except Exception as e:
            print("error; {0}".format(e))

