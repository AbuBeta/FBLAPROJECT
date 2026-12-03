from time import sleep
import requests
import os
import streamlit as st


#cool utility library i made :)

#os stuff
def osinit():
    os.makedirs("assets", exist_ok=True)
    os.makedirs("assets/user", exist_ok=True)
    os.makedirs("assets/user/runtime", exist_ok=True)

#geoapify stuff
api_key = "319b4a0d330e41a4bb91ce1e01c60798" #HEY! dont steal this please.
api_url = "https://api.geoapify.com/v1/geocode/search?text=38%20Upper%20Montagu%20Street%2C%20Westminster%20W1H%201LJ%2C%20United%20Kingdom&apiKey=319b4a0d330e41a4bb91ce1e01c60798" #geopapify api link

def get_places(latitude, longitude):
    parameters = {
        "categories": "leisure.park",
        "filter": f"circle:{longitude},{latitude},5000",
        "limit": 50,
        "apiKey": api_key
    } #sources 2 and 3

    response = requests.get(api_url, params=parameters)
    data = response.json()

    return data

#PLAYER CLASS
class Player:
    def __init__(self):
        self.name = ""
        self.achievements = []
        self.LOCATION_COINS = 0

def playerLoad(player):
    nameInput = st.text_input("What is the name of your account? ")
    if not nameInput:
        return False
    filename = f"assets/user/runtime/{nameInput}.fblasave"
    

    try:
        with open(filename, "r") as f:
            saveFile = f.read()
    except Exception:
            st.write("Your account wasn't found, create a new account please.")
            sleep(1)
            return False

    readable = saveFile.split("|")

    try:
        player.name = readable[0]
        player.LOCATION_COINS = int(readable[1])
        player.achievements.extend(readable[2:])
    except Exception:
        st.write("There was an error in the files save formatting.")
        return False

    return True

def locationCoinAdder(player, amount):
    st.write(f"+{amount} LOCATION COINS!")
    sleep(1)
    player.LOCATION_COINS += amount
    st.write(f"Current locations coins: {player.LOCATION_COINS}")
    sleep(1)

def achievmentAwarder(player, name, description):
    st.write("+1 ACHIEVMENT!")
    player.achievements.append(name)
    sleep(1)
    st.write(f"Achievment Name: {str(name)}")
    sleep(0.7)
    st.write(f"Achievment Description: {str(description)}")
    sleep(2)
    st.write("")

def playerSave(player):
    filename = f"assets/user/runtime/{player.name}.fblasave"

    with open(filename, "w") as f:
        f.write(f"{player.name}|{player.LOCATION_COINS}|")
        f.write("|".join(player.achievements))

    st.write("Saved!")
    sleep(1)

def greet():
    st.write("Welcome to our FBLA team's Interactive Program:")
    sleep(1)
    st.write("Created by Chand, Beck, and Benji:")
    sleep(0.8)
    st.write("Drumroll please.....")
    sleep(1.15)
    st.write("The Q/A Interactive Game!")
    sleep(2)
    st.write("")
    st.write("So the way this is going to work is going to be fun.")
    sleep(2)
    st.write("")
    st.write("So theres going to a small monetary system called LOCATION COINS!")
    sleep(1.5)
    st.write("You can gain these from answering questions truthfully about places you've been.")
    sleep(1.5)
    st.write("But that's enough of your time, let's ask some questions from you.")
    sleep(2)

def getLocation(zipcode, api_key): #source 2
    url = "https://api.geoapify.com/v1/geocode/search"

    stuff = {
        "postcode": zipcode,
        "country": "United States",
        "format": "json",
        "apiKey": api_key
    }

    response = requests.get(url, params=stuff)
    data = response.json()

    if data.get("results"):
        latitude = data["results"][0]["lat"]
        longitude = data["results"][0]["lon"]

        return latitude, longitude

    return None

#Q/A part
def askDecision(choice1):
    st.write("") #newline
    
    st.write("Back to you, now.")
    sleep(0.7)
    st.write("Answer these questions truthfully as well.")
    sleep(2)

    st.write(f"Have you ever been to {choice1} (y/n)?")
    returnInput = st.radio(">> ", ["Y", "N"], key=choice1)

    return returnInput
