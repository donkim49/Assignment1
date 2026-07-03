"""
Albums Archive 1.0
CP1404/CP5632 Assignment 1
Name: Donald Kimutai Too
GitHub URL: https://github.com/donkim49/Assignment1/blob/main/assignment1.py
"""

import random
from operator import itemgetter

FILENAME = "albums.csv"
REQUIRED_STATUS = "r"
COMPLETED_STATUS = "c"
TITLE_INDEX = 0
ARTIST_INDEX = 1
YEAR_INDEX = 2
STATUS_INDEX = 3
MENU = """Menu:
D - Display all albums
R - Recommend a random album
A - Add a new album
M - Mark an album as completed
Q - Quit"""


def main():
    """Run the Albums Archive program."""
    print("Albums Archive 1.0 - by [Your Name]")
    albums = load_albums(FILENAME)
    print(f"{len(albums)} albums loaded from {FILENAME}")
    print(MENU)
    choice = input(">>> ").upper()
    while choice != "Q":
        if choice == "D":
            display_albums(albums)
        elif choice == "R":
            recommend_album(albums)
        elif choice == "A":
            add_album(albums)
        elif choice == "M":
            complete_album(albums)
        else:
            print("Invalid menu choice")
        print(MENU)
        choice = input(">>> ").upper()
    save_albums(FILENAME, albums)
    print(f"{len(albums)} albums saved to {FILENAME}")
    print("Have a nice day :)")


def load_albums(filename):
    """Load and return albums from the CSV file as a list of lists."""
    albums = []
    try:
        with open(filename, "r") as in_file:
            for line in in_file:
                parts = line.strip().split(",")
                parts[YEAR_INDEX] = int(parts[YEAR_INDEX])
                albums.append(parts)
    except FileNotFoundError:
        print(f"Error, {filename} not found!")
    return albums


def save_albums(filename, albums):
    """Save albums list to the CSV file."""
    with open(filename, "w") as out_file:
        for album in albums:
            out_file.write(
                f"{album[TITLE_INDEX]},{album[ARTIST_INDEX]},{album[YEAR_INDEX]},{album[STATUS_INDEX]}\n"
            )


def display_albums(albums):
    """Display all albums sorted by status then year."""
    if not albums:
        print("No albums!")
        return
    sorted_albums = sorted(albums, key=itemgetter(STATUS_INDEX, YEAR_INDEX))
    title_width = max(len(album[TITLE_INDEX]) for album in albums)
    artist_width = max(len(album[ARTIST_INDEX]) for album in albums)
    for i, album in enumerate(sorted_albums, 1):
        prefix = "*" if album[STATUS_INDEX] == REQUIRED_STATUS else " "
        print(
            f"{prefix}{i}. {album[TITLE_INDEX]:{title_width}} by {album[ARTIST_INDEX]:{artist_width}} {album[YEAR_INDEX]}"
        )
    required_count = sum(1 for album in albums if album[STATUS_INDEX] == REQUIRED_STATUS)
    print(f"{len(albums)} albums in archive. You still want to listen to {required_count} albums.")


def recommend_album(albums):
    """Display a random required album recommendation."""
    required = [album for album in albums if album[STATUS_INDEX] == REQUIRED_STATUS]
    if not required:
        print("No albums left to listen to!")
        return
    album = random.choice(required)
    print("Not sure what to listen to next?")
    print(f"How about... {album[TITLE_INDEX]} by {album[ARTIST_INDEX]}?")


def add_album(albums):
    """Prompt for and add a new required album to the list."""
    title = get_string("Title")
    artist = get_string("Artist")
    year = get_positive_int("Year")
    albums.append([title, artist, year, REQUIRED_STATUS])
    print(f"{title} by {artist} ({year}) added to Albums Archive.")


def complete_album(albums):
    """Mark a required album as completed."""
    required = [album for album in albums if album[STATUS_INDEX] == REQUIRED_STATUS]
    if not required:
        print("No required albums.")
        return
    display_albums(albums)
    print("Enter the number of an album to mark as completed")
    sorted_albums = sorted(albums, key=itemgetter(STATUS_INDEX, YEAR_INDEX))
    album_number = get_album_number(len(sorted_albums))
    chosen = sorted_albums[album_number - 1]
    if chosen[STATUS_INDEX] == COMPLETED_STATUS:
        print(f"You have already completed {chosen[TITLE_INDEX]}")
    else:
        chosen[STATUS_INDEX] = COMPLETED_STATUS
        print(f"{chosen[TITLE_INDEX]} by {chosen[ARTIST_INDEX]} completed!")


def get_string(prompt):
    """Get a non-blank string from the user with the given prompt."""
    value = input(f"{prompt}: ")
    while not value:
        print("Input cannot be blank")
        value = input(f"{prompt}: ")
    return value


def get_positive_int(prompt):
    """Get a positive integer from the user with the given prompt."""
    while True:
        try:
            value = int(input(f"{prompt}: "))
            if value <= 0:
                print("Number must be > 0")
            else:
                return value
        except ValueError:
            print("Invalid input; enter a valid number")


def get_album_number(max_number):
    """Get a valid album number from the user between 1 and max_number."""
    while True:
        try:
            number = int(input(">>> "))
            if number <= 0:
                print("Number must be > 0")
            elif number > max_number:
                print("Invalid album number")
            else:
                return number
        except ValueError:
            print("Invalid input; enter a valid number")


main()
