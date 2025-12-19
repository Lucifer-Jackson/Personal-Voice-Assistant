import speech_recognition as sr
import pywhatkit as pk
import webbrowser
import datetime as dt
import pyttsx3
import os
from wikipedia.wikipedia import search
from pyautogui import click, hotkey
from bs4 import BeautifulSoup
from keyboard import press
from time import sleep
from pytube import YouTube
import pyperclip

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[0].id)
engine.setProperty('rate',180)
date = dt.datetime.now().strftime("%B %d")

def say(audio):
    engine.say(audio)
    engine.runAndWait()

def wishes():
    hour = int(dt.datetime.now().hour)
    if hour>=0 and hour<12:
        print("Good Morning Sir")
        say("Good Morning Sir!")
    elif hour>12 and hour<16:
        print("Good Afternoon Sir")
        say("Good Afternoon Sir")
    else:
        print("Good Evening Sir")
        say("Good Evening Sir")
    print("This is Jarvis, Can I help you?")
    say("This is Jarvis, can i help you??")

    if date == 'Janurary 1':
        print("Happy New Year Sir")
        say("Happy New Year Sir!")
    
    elif date == 'January 24':
        print("And also, it's the birthday of Disha, Sir")
        say("And also, it's the birthday of Disha, Sir!")
    
    elif date == 'January 26':
        print("And also, it's republic day sir")
        say("And also, it's republic day sir!")

    elif date == 'February 6':
        print("And also, it's the anniversary of your parents, sir")
        say("And also, it's the anniversary of your parents, Sir!")
    
    elif date == 'April 1':
        print("And also, it's the clown's day, Sir")
        say("And also, it's the clown's day, Sir!")
    
    elif date == 'April 2':
        print("And also, India won the 2011 world cup on this day sir")
        say("And also, India won the 2011 world cup on this day sir!")

    elif date == 'April 10':
        print("And also, it's the birthday of Zakeer, sir")
        say("And also, it's the birthday of zakeer, sir!")
    
    elif date == 'April 11':
        print("And also, it's the birthday of Akshita sir")
        say("And also, it's the birthday of Akshita, Sir!")
    
    elif date == 'April 30':
        print("And also it's the birthday of your Maiyaa sir")
        say("And also, it's the birthday of your maiyaa, Sir!!")
    
    elif date == 'May 12':
        print("And also it's the birthday of Komal sir")
        say("And also, it's the birthday of komal, Sir!!")

    elif date == 'May 26':
        print("And also, it's the birthday of Yash sir")
        say("And also, it's the birthday of yash, sir!!")

    elif date == 'May 27':
        print("And also, it's the birthday of Goldy, sir")
        say("And also, it's the birthday of goldy, sir!")
    
    elif date == 'June 17':
        print("And also it's the birthday of Jayaaraj sir")
        say("And also, it's the birthday of Jayaraaj sir!")
    
    elif date == 'July 2':
        print("And also it's the birthday of Anushri sir")
        say("And also, it's the birthday of anushri, Sir!")

    elif date == 'July 7':
        print("And also it's the birthday of Dhoni sir")
        say("And also, it's the birthday of dhoni, Sir!")
    
    elif date == 'July 10':
        print("And also it's the birthday of Sounita sir")
        say("And also, it's the birthday of sounita, Sir!")
    
    elif date == 'July 14':
        print("And also it's the birthday of Debjeet sir")
        say("And also, it's the birthday of debjeet, Sir!")

    elif date == 'August 15':
        print("And also it's the Independence day sir")
        say("And also, it's the independence day, sir!")
    
    elif date == 'September 5':
        print("And also it's the birthday of your sister and it's the teachers' day sir")
        say("And also, it's the birthday of your sister, sir, and also it's the teachers' day, sir!")
    
    elif date == 'September 17':
        print("And also it's the birthday of our Prime Minister sir")
        say("And also, it's the birthday of our prime minister, sir!")
    
    elif date == 'October 5':
        print("And also it's the birthday of Ayushhmaan sir")
        say("And also, it's the birthday of Ayushhmaan, Sir!")
    
    elif date == 'November 7':
        print("And also it's the birthday of Ajmal sir")
        say("And also, it's the birthday of Ajmal, Sir!")

    elif date == 'November 22':
        print("And also it's the birthday of your Birodar sir")
        say("And also, it's the birthday of your birodar, sir!")
    
    elif date == 'December 25':
        print("And also merry Christmas sir")
        say("And also,merry christmas sir!")
    
    elif date == 'December 31':
        print("And also, Happy New Year's eve sir")
        say("And also, happy new year's eve, sir!")

def Order():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say Something...")
        r.pause_threshold = 0.5
        r.energy_threshold = 500
        audio = r.listen(source)

    try:
        print("Converting...")
        command = r.recognize_google(audio,language = 'en-in')
        print(f"Sir : {command}\n")
    except Exception as e:
        print("Please Repeat...")
        return "None"
    return command

if __name__ == "__main__":
    wishes()
    while True:
        command = Order().lower()

        if 'brave' in command:
            C = "C:\\Users\\sande\\AppData\\Local\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
            print("Opening Brave...")
            say("Opening Brave")
            os.startfile(C)
            print("Done sir")
            say("Done, sir")
        
        elif 'tekken' in command:
            C = "E:\\Games\\Tekken_3.exe"
            print("Playing Tekken 3...")
            say("Playing Tekken 3")
            os.startfile(C)
            print("Done sir")
            say("Done, Sir")

        elif 'screenshots' in command:
            C = "C:\\Users\\sande\\OneDrive\\Pictures\\Screenshots"
            print("Opening the Screenshots Folder...")
            say("Opening the screenshots folder")
            os.startfile(C)
            print("Done sir")
            say("Done, sir")

        elif 'start' in command:
            name = command.replace("play","")
            name = name.replace("movie","")
            name = name.replace("start","")
            Name = str(name)
            Name = Name.title()
            try:
                C = f"D:\\{Name}.mkv"
                C = C.replace("\\ ","\\")
                os.startfile(C)
                print(f"Playing {Name}")
                say(f"Playing {Name}")
            except Exception as e:
                C = f"D:\\{Name}.mp4"
                C = C.replace("\\ ","\\")
                os.startfile(C)
                print(f"Playing {Name}")
                say(f"Playing {Name}")

        elif 'play' in command:
            name = command.replace("play","")
            name = name.replace("on youtube","")
            Name = str(name)
            print(f"Playing {Name}")
            say(f"playing {Name}")
            pk.playonyt(Name)
        
        elif 'download' in command:
            name = command.replace("download","")
            name = name.replace("video","")
            name = name.replace("this","")
            name = name.replace("jarvis","")
            Name = str(name)
            pk.playonyt(Name)
            sleep(8)
            click(x=411, y=447)
            sleep(1)
            click(x=584, y=56)
            sleep(0.5)
            hotkey('ctrl','c')
            value = pyperclip.paste()
            Link = str(value)
            def downloadloadload(link):
                url = YouTube(link)
                video = url.streams.get_highest_resolution()
                video.download('E:\\ytbs')
            downloadloadload(Link)

        elif 'command prompt' in command:
            print("Opening Command Prompt...")
            say("Opening command prompt")
            C = 'C:\\Windows\\system32\\cmd.exe'
            os.startfile(C)
            print("Done sir")
            say("Done, sir!")

        elif 'notepad' in command:
            print("Opening Notepad...")
            say("opening notepad")
            C = 'C:\\Windows\\system32\\notepad.exe'
            os.startfile(C)
            print("Done sir")
            say("Done, sir!")

        elif 'powershell' in command:
            print("Opening Powershell...")
            say("opening powershell")
            C = 'C:\\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe'
            os.startfile(C)
            print("Done Sir.")
            say("Done sir!")

        elif 'open' in command:
            name = command.replace("open","")
            name = name.replace("website","")
            Name = str(name)
            print(f"Opening {Name}...")
            say(f"opening {Name}")
            pk.search(Name)
            sleep(3)
            click(x=176, y=233)
            print("Done sir")
            say("Done sir!")
        
        elif 'speed test' in command:
            print("Just a moment sir...")
            say("just a moment sir")
            webbrowser.open('https://www.google.com/search?q=speed+test&oq=speed+test&aqs=chrome.0.69i59l2.2244j0j1&sourceid=chrome&ie=UTF-8')
            sleep(4)
            click(x=581, y=403)

        elif 'go to sleep' in command:
            print("Ok Sir...")
            say("Ok sir")
            break
        
        elif 'good night' in command:
            hour = dt.datetime.now().hour
            if hour > 20 or hour < 4:
                print("Alright Sir, Good Night...")
                say("alright sir, good night")
            else:
                print("Sir, it's not night yet...")
                say("Sir! it's not night yet")