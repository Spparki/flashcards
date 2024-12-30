"""Main script of flashcards programm
    includes start menu of program"""

import cards_io_manager
import test_manager
import cards_prior_del
import test_manager
from pynput import keyboard


def on_press(key):
    try:
        if key.char == '1':
            print("Wybrano opcję 1")
    except AttributeError:
        print("Naciśnięto klawisz specjalny")


def on_release(key):
    if key == keyboard.Key.esc:
        print("Zakończono program flashcards.")
        return False


def main():
    print("FLASHCARDS")
    print("Welcome in Flashcards programme. Please choose an option: \n"
          "1. Create/ Delate flashcards\n"
          "2. Plan a test\n"
          "3. View statistics\n"
          "Esc. Exit")  # main menu structure
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()


main()
