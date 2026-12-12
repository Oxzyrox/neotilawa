# mimi is a nice cat
# github : https://github.com/MohssineX
# Copyright (C) 2026 Mohssine <https://github.com/MohssineX>
# SPDX-License-Identifier: GPL-3.0-only

# core.py

# Import libraries

from config import COLOR_GREEN, COLOR_RED, COLOR_YELLOW, COLOR_RESET
import config as cfg
import logo
from datetime import datetime
import input_handler
import player
import downloader
from logger import log_error

# Functions 

# Function shearsh surah

def surah_searsh():
    checkfound = False
    user_action = input(f"Enter name surah for searsh or [q-Quit | r-Restart] : ")
    try :
        user_action = int(user_action)
    except ValueError :
        user_action = str(user_action)
    checktype = f"{type(user_action)}"
    if "int" in checktype and 1<=user_action<=114:
        print(f"[{user_action}] {cfg.Names_SURAHS[user_action]}")
    elif "int" in checktype:
        print("The surah is not found")

    elif "str" in checktype: 
        for i in range(1 , 115):
            if user_action.upper() in cfg.Names_SURAHS[i].upper() :
                print(f"[{i}] - {cfg.Names_SURAHS[i]}")
                checkfound = True
            
        if not checkfound :
            print("The surah is not found")
    else :
        if user_action.lower() == "q":
            return "q"
        
        if user_action.lower() == "r":
            return "r"
        
        
    
    user_action = str(user_action)
    return user_action


def run():
    running = True

    while running:
        print("\033c", end="")

        print(f"{COLOR_GREEN}{logo.logo}{COLOR_RESET}")

        if datetime.now().weekday() == 4: # Friday
            print(f"{COLOR_GREEN}Jumu'ah Mubarak! Don't forget Surah Al-Kahf{COLOR_RESET}")
            print("")

        print(f"{COLOR_YELLOW}Welcome to the {cfg.appName} app{COLOR_RESET}")
        print("")

        input(f"Press the Enter button to start using the {cfg.appName} : ")
        print("")

        result = input_handler.get_user_input()
        
        try :
            checkLen = len(result)
            if checkLen == 4:
                option, reciter, url, Nsurahint = result
        except TypeError :
            option = result
                
        

        while True:
            if option == 1:
                    try:
                        user_action = player.play_surah(url, Nsurahint)
                        break

                    except Exception:
                        log_error()
                        input(f"{COLOR_RED}Err201 : Streaming failed [Check your internet or Wi-Fi connection and try again]>>>{COLOR_RESET}")
                        print("")

            elif option == 2:
                try:
                    user_action = downloader.download_surah(url, reciter, Nsurahint)
                    break

                except Exception:
                    log_error()
                    print("")
                    input(f"{COLOR_RED}Err202 : Download failed [Check your internet connection, available disk space, and folder write permissions]>>>{COLOR_RESET}")
                    print("")
            elif option == 3 :
                while True :
                    user_action = surah_searsh()
                    if user_action.strip().lower() == "q" or user_action.strip().lower() == "r":
                        break
                break
            elif option == 4 :
                user_action = "q"
                print("The feature is not found , Now !!!")
                break


        while True:
            user_action = user_action.strip().lower()
            if user_action == "q":
                print("")
                print(f"{COLOR_YELLOW}Thank you for using TilawaPlayer!{COLOR_RESET}")
                running = False
                break

            elif user_action == "r":
                print("\033c" , end="")
                break
            

            else:
                print("")
                print(f"{COLOR_RED}Err105 : Invalid choice [Please enter 'r' to restart or 'q' to quit]{COLOR_RESET}")
                print("")
                user_action = input(f"{COLOR_GREEN}Type 'r' to restart or 'q' to quit : {COLOR_RESET}")
