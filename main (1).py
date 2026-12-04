import lib
from time import sleep
import random #im feeling random today
import os
import streamlit as st
st.title("Local Explorer!")


# hiya
if not st.session_state.get("loggedIn"): lib.greet()
st.write("")
st.write("")

#VARIABLES AND INITIALIZERS
if "player" not in st.session_state:
    st.session_state.player = lib.Player()
    st.session_state.loggedIn = False
player = st.session_state.player
lib.osinit()
parkNames = [] #stores park names
playerLoadLoopBool = True
while not st.session_state.loggedIn:
    playerLoadString = st.radio("Have you already made an account (y/n)?", ["Y", "N"], index=None)
    if playerLoadString is None: st.stop()
    if (playerLoadString.upper() == "Y"):
        st.write("Welcome back!")
        sleep(1)
        loaded = lib.playerLoad(player)
        if loaded == True:
            st.write("Loading your account...")
            sleep(2)
            st.write(f"First of all, your account name: {player.name}.")
            sleep(1)
            st.write(f"Your achievement(s): {player.achievements}.")
            sleep(1)
            st.write(f"Here's how many LOCATION COINS you have: {player.LOCATION_COINS}.")
            sleep(1)
            st.write("")
            st.write("")
            st.write("Heres a quick random line for you:")
            sleep(1)
            spicerUpper = random.randint(1, 3)
            if spicerUpper == 1:
                st.write("So, have you been to any new places?")
            if spicerUpper == 2:
                st.write("Any reccomendations or bugs you've found? Email them to redstonedude1056@gmail.com")
            if spicerUpper == 3:
                st.write("If you find any parks that arent covered in this program in you zip code, then don't tell anyone.")
            sleep(2)
            st.write("Loading game...")
            sleep(3)
            playerLoadLoopBool = False
            st.session_state.loggedIn = True
        elif loaded == False:
            st.stop()

    elif (playerLoadString.upper() == "N"):
        player.name = st.text_input("Make your username: ")
        if not player.name: st.stop()
        filename = f"assets/user/runtime/{player.name}.fblasave"

        if os.path.exists(filename) and st.session_state.get("newName") != player.name:
            st.write("Sorry, that username is already taken. Try another one!")
            st.stop()
        else:
            st.write("Okay, you'll start fresh then!")
            lib.playerSave(player)
            st.session_state.newName = player.name
            sleep(1)
            st.write("Loading game...")
            sleep(3)
            st.session_state.loggedIn = True
            break

    else:
        st.write("Your reponse wasn't recognized. Enter Y for yes and N for no.")
        st.stop()


#MAIN LOOP
st.write("")
st.write("")
st.write("")
st.write("")
st.write("")

zipCodeBool = "randomPark" in st.session_state
while zipCodeBool == False:
    #zipcode interactable thingy
    zipcode = st.text_input("Enter your ZIP code: ")
    if not zipcode: st.stop()
    st.write("Loading...")
    st.write("")

    #source 1
    location = lib.getLocation(zipcode, lib.api_key)

    if location: #lil snippet from github
        latitude, longitude = location

        places = lib.get_places(latitude, longitude)
        for place in places.get("features", []):
            name = place["properties"].get("name")

            if name and name not in parkNames:
                parkNames.append(name)

    else:
        st.write("The ZIP code you entered is invalid.")
        st.stop()


    if len(parkNames) < 10:
        st.write("Not enough parks found for this ZIP code.")
        sleep(1)
        st.write("Try again later.")
        sleep(2)
        st.stop()
    else:
        randomPark = random.sample(list(dict.fromkeys(parkNames)), 10)
        st.session_state.randomPark = randomPark
        zipCodeBool = True;

randomPark = st.session_state.randomPark
st.write("Done!")
sleep(1)
            

#new code goes here after snippet
if "baseCoins" not in st.session_state:
    st.session_state.baseCoins = player.LOCATION_COINS
player.LOCATION_COINS = st.session_state.baseCoins
st.write("Thank you for answering truthfully!")
sleep(1)
lib.locationCoinAdder(player, 5)
sleep(3)

receivedInput1 = lib.askDecision(randomPark[0])
receivedInput1 = lib.askDecision(randomPark[0])
if receivedInput1 is None: st.stop()

if receivedInput1.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput1.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[0]}.")
    sleep(2)

receivedInput2 = lib.askDecision(randomPark[1])
receivedInput2 = lib.askDecision(randomPark[0])
if receivedInput1 is None: st.stop()

if receivedInput2.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput2.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[1]}.")
    sleep(2)

receivedInput3 = lib.askDecision(randomPark[2])
receivedInput3 = lib.askDecision(randomPark[0])
if receivedInput1 is None: st.stop()
    
if receivedInput3.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput3.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[2]}.")
    sleep(2)

receivedInput4 = lib.askDecision(randomPark[3])
receivedInput4 = lib.askDecision(randomPark[0])
if receivedInput1 is None: st.stop()
        
if receivedInput4.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput4.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[3]}.")
    sleep(2)

receivedInput5 = lib.askDecision(randomPark[4])
receivedInput5 = lib.askDecision(randomPark[0])
if receivedInput1 is None: st.stop()
            
if receivedInput5.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput5.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[4]}.")
    sleep(2)

st.write("Based on your choices, our program has decided 5 parks you may want to visit.")
sleep(1)
st.write("DRUMROLL PLEASE......")
sleep(2)
st.write(f"And the parks are: {randomPark[5]}, {randomPark[6]}, {randomPark[7]}, {randomPark[8]}, {randomPark[9]}")
sleep(5)
st.write(f"Your Location Coin Score: {player.LOCATION_COINS}")

if "Exclusive Traveler" not in player.achievements:
    if player.LOCATION_COINS >= 25:
        st.write("Wow, it looks like you've been to a lot of places!")
        lib.achievmentAwarder(player, "Exclusive Traveler", "An award for going to a crazy amount of places!")
        sleep(1)

if "Pity" not in player.achievements:
    if player.LOCATION_COINS <= 5:
        lib.achievmentAwarder(player, "Pity", "An award for going to...      ...nowhere.")
        sleep(1)

lib.playerSave(player)
st.write("")
st.write("")
sleep(3)
st.button("Exit")

#AND OUR BIBLIOGRAPY 
#https://apidocs.geoapify.com/docs/geocoding                   SOURCE 1
#https://apidocs.geoapify.com/docs/places                      SOURCE 2
#https://requests.readthedocs.io/en/latest/user/quickstart     SOURCE 3
