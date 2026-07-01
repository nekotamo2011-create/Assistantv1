import socket 
import time
import os
from pathlib import Path
import webbrowser
from datetime import datetime
import random
from ollama import chat
import pyshark


def skener():
    while True:
        ip = int(input("input the ip: "))

        for port in range(1,1025):
            s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
            s.settimeout(0.1)

            if  s.connect_ex((ip,port)) == 0:
                print(f"port {port} je otvoren")

            s.close()
            time.sleep(600)


def fajl():
    disk = Path("c:\\")
    for file in disk.rglob("*"):
        print(file)
        

def ugasiti():
    os.system("shutdown /s /t 0")

def help():
    print("")
    print("scan----scan ip and ports")
    print("")
    print("shutdown--------shutdown computer")
    print("")
    print("files--------list all files on c drive")
    print("")
    print("google----------opens Google")
    print("")
    print("YT----------opens YouTube")
    print("")
    print("restart--------restarts computer")
    print("")
    print("whoami--------who is user")
    print("")
    print("open-------opens file or program")
    print("")
    print("time-------shows current date, year, hours, minutes and seconds")
    print("")
    print("random---------generates random numbers")
    print("")
    print("note---------you can make a note")
    print("")
    print("chatbot---------you can chat with me")
    print("")
    print("Pybuger---------you can debug Python code")
    print("")
    print("Pyshark---------you can capture network packets")
    print("")

def google():
    a = input("search: ")
    webbrowser.open(f"https://www.google.com/search?q={a}")

def YT():
    a = input("search: ")
    webbrowser.open(f"https://www.youtube.com/results?search_query={a}")

def restart():
    os.system("shutdown /r /t 0")

def who():
    print("User")

def otvori():
    a = input("search: ")
    os.startfile(a)

def vreme():
    vreme = datetime.now()
    print(vreme)

def nasumicno():
    print("generating random number")
    a = int(input("from what number do you want to generate random number: "))
    b = int(input("to what number do you want to generate random number: "))
    c = random.randint(a,b)
    print(c)

def note():
    print("MAKING NOTE")
    a=input("Name of note: ")
    b=open(f"{a}.txt","w")
    b.write(input("write what you want to be written: "))
    b.close()

def chatbot():
    print("Hello, I am your assistant. How can I help you today?")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        response = chat(
            model='llama3.2',
            messages=[
                {
                    'role': 'user',
                    'content': user_input,
                },
            ],
        )

        print("Assistant:", response['message']['content'])

def Pybuger():
    kod = input("Enter the code: ")
    response = chat(
        model='llama3.2',
        messages=[
            {
                'role': 'system',
                'content': """you are expert for Python.
                explain what the code does and how it works in detail.
                find mistakes in the code and explain how to fix them.
                if there are no mistakes, say that the code is correct and explain why it is correct and how to make it better.
                """,
            },
        ],
    )
    print(response['message']['content'])

def Pyshark():
    

# 1. Definišite tačnu putanju do tshark.exe (ovo je standardna lokacija na Windows-u)
    tshark_lokacija = r'C:\Program Files\Wireshark\tshark.exe'

# 2. Prosledite putanju u LiveCapture
# Izostavili smo 'interface' da bi Windows sam izabrao aktivnu karticu
    capture = pyshark.LiveCapture(tshark_path=tshark_lokacija)

    print("Starting packet capture on Windows...")

    for packet in capture.sniff_continuously(packet_count=40):
        try:
            print(f"Paket detektovan: {packet.highest_layer} | Dužina: {packet.length} bytes")
        except AttributeError:
            pass


while True:
    pitanje = input("What do you want me to do?")
    if pitanje == "scan":
        skener()

    elif pitanje == "shutdown":
        ugasiti()

    elif pitanje == "files":
        fajl()
    
    elif pitanje == "YT":
        YT()

    elif pitanje == "google":
        google()

    elif pitanje == "help":
        help()
    elif pitanje == "restart":
        restart()
    
    elif pitanje == "whoami":
        who()
    elif pitanje == "open":
        otvori()
    elif pitanje == "time":
        vreme()
    elif pitanje == "random":
        nasumicno()
    elif pitanje == "note":
        note()
    elif pitanje == "chatbot":
        chatbot()
    elif pitanje == "Pybuger":
        Pybuger()
    elif pitanje == "Pyshark":
        Pyshark()
    else:
        print("")


    