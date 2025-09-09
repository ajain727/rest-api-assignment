#!/usr/bin/env python3
import re
import sys
import json
import requests

API_URL = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

def prompt_nonempty(label):
    while True:
        v = input(f"{label}: ").strip()
        if v:
            return v
        print("Please enter a value.")

def prompt_ucid():
    while True:
        ucid = input("UCID (your initials + a number, e.g., aj1): ").strip()
        if re.match(r"^[A-Za-z]{2,}\d+$", ucid):
            return ucid
        print("UCID must be your initials followed by a number (e.g., aj1).")

def prompt_section():
    s = input("Section : ").strip() or "101"
    if s not in ("101", "103"):
        print("Section must be 101 or 103.")
        return prompt_section()
    return s

def post_record(payload):
    try:
        r = requests.post(API_URL, json=payload, timeout=10)
        r.raise_for_status()
        print(f"POST {r.status_code}")
        print(r.text)
    except requests.exceptions.HTTPError as e:
        print(f"Server error: {r.status_code}\n{r.text}")
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")

def get_record(ucid, section):
    try:
        r = requests.get(API_URL, params={"UCID": ucid, "section": section}, timeout=10)
        r.raise_for_status()
        print(f"GET {r.status_code}")
        print(r.text)
    except requests.exceptions.HTTPError:
        print(f"GET failed: {r.status_code}\n{r.text}")
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")

def put_record(payload):
    try:
        r = requests.put(API_URL, json=payload, timeout=10)
        r.raise_for_status()
        print(f"PUT {r.status_code}")
        print(r.text)
    except requests.exceptions.HTTPError:
        print(f"PUT failed: {r.status_code}\n{r.text}")
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")

def delete_record(ucid, section):
    try:
        r = requests.delete(API_URL, params={"UCID": ucid, "section": section}, timeout=10)
        r.raise_for_status()
        print(f"DELETE {r.status_code}")
        print(r.text)
    except requests.exceptions.HTTPError:
        print(f"DELETE failed: {r.status_code}\n{r.text}")
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")

def build_payload():
    print("\nEnter your details (these become the JSON body):\n")
    ucid = prompt_ucid()
    first_name = prompt_nonempty("First Name")
    last_name = prompt_nonempty("Last Name")
    github_username = prompt_nonempty("GitHub Username")
    discord_username = prompt_nonempty("Discord Username (the one people can @ mention/DM)")
    favorite_cartoon = prompt_nonempty("Favorite Cartoon")
    favorite_language = prompt_nonempty("Favorite Programming Language")
    movie_or_game_or_book = prompt_nonempty("Your favorite Movie, Game, or Book")
    section = prompt_section()

    return {
        "UCID": ucid,
        "first_name": first_name,
        "last_name": last_name,
        "github_username": github_username,
        "discord_username": discord_username,
        "favorite_cartoon": favorite_cartoon,
        "favorite_language": favorite_language,
        "movie_or_game_or_book": movie_or_game_or_book,
        "section": section
    }

def main():
    print("Student Info API client")
    print("[1] POST (create)  [2] GET (read)  [3] PUT (update)  [4] DELETE (remove)")
    choice = input("Choose an action [1]: ").strip() or "1"

    if choice == "1":
        payload = build_payload()
        post_record(payload)
    elif choice == "2":
        ucid = prompt_ucid()
        section = prompt_section()
        get_record(ucid, section)
    elif choice == "3":
        print("PUT updates the whole record—enter fields again with the corrections.")
        payload = build_payload()
        put_record(payload)
    elif choice == "4":
        ucid = prompt_ucid()
        section = prompt_section()
        delete_record(ucid, section)
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()

