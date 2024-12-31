"""Main script of flashcards programm
    includes start menu of program"""

import cards_io_manager
# import test_manager
# import cards_prior_del
# import test_manager
import curses


def creating_script(stdscr):
    stdscr.clear()
    stdscr.addstr("Input concept: ")
    stdscr.refresh()
    concept = stdscr.getstr().decode('utf-8')
    stdscr.addstr("Input definition: ")
    stdscr.refresh()
    definition = stdscr.getstr().decode('utf-8')
    if not (cards_io_manager.create_flashcard(concept, definition)):
        stdscr.addstr("\nFlashcard already exists! Press any key to try"
                      "again.\n")
        stdscr.refresh()
        curses.noecho()
        while True:
            key = stdscr.getch()
            if key:
                curses.echo()
                creating_script(stdscr)
                break
    else:
        stdscr.clear()
        stdscr.addstr("Created a flashcard.\n")
        stdscr.addstr("Press any key to continue")
        stdscr.refresh()
        return


def deleting_script(stdscr):
    # Funkcja sprawna
    stdscr.clear()
    stdscr.addstr("You may delete flashcard with concrete concept.\n")
    stdscr.addstr("Input concept: ")
    stdscr.refresh()
    concept = stdscr.getstr().decode('utf-8')
    if (cards_io_manager.delate_flashcard(concept)) == "NotFound":
        stdscr.addstr("\nFlashcard doesn't exists! Press any key to try"
                      "again.\n")
        stdscr.refresh()
        curses.noecho()
        while True:
            key = stdscr.getch()
            if key:
                curses.echo()
                creating_script(stdscr)
                break
    else:
        stdscr.clear()
        stdscr.addstr("Deleted flashcard.\n")
        stdscr.addstr("Press any key to continue")
        stdscr.refresh()
        return


def main(stdscr):
    # Wyłączenie wyświetlania wpisywanych znaków
    curses.noecho()
    while True:
        # Czyszczenie ekranu

        # Wyświetlenie menu
        stdscr.addstr("FLASHCARDS\n")
        stdscr.addstr(
            "Welcome to Flashcards program. Please choose an option:\n"
            "1: Create/ Delete flashcards\n"
            "2: Plan a test\n"
            "3: View statistics\n"
            "Q: Quit Flashcards\n")
        stdscr.refresh()
        while True:
            key = stdscr.getch()
            if key:
                break
        if key == ord('1'):
            while True:
                while True:
                    key = stdscr.getch()
                    if key:
                        stdscr.clear()
                        break
                stdscr.clear()
                stdscr.addstr("You pressed 1! (Create/ Delete flashcards)\n")
                stdscr.addstr("1: Create a new flashcard\n"
                              "2: Delete a flashcard\n"
                              "3: Back to Main Menu\n")
                stdscr.refresh()
                while True:
                    key = stdscr.getch()
                    if key:
                        stdscr.clear()
                        break
                if key == ord('1'):
                    curses.echo()
                    creating_script(stdscr)
                    curses.noecho()
                if key == ord('2'):
                    curses.echo()
                    deleting_script(stdscr)
                    curses.noecho
                if key == ord('3'):
                    break
        elif key == ord('2'):
            stdscr.clear()
            stdscr.addstr("You pressed 2! (Plan a test)\n")
        elif key == ord('3'):
            stdscr.clear()
            stdscr.addstr("You pressed 3! (View statistics)\n")
        elif key == ord('q'):
            # W przypadku naciśnięcia 'q' - pytanie o zakończenie programu
            stdscr.clear()
            stdscr.addstr("Are you sure you want to quit? (Y/n)\n")
            stdscr.refresh()

            while True:
                response = stdscr.getch()
                # Reakcja na 'Y' - zakończenie programu
                if response == ord('Y') or response == ord('y'):
                    return  # Zakończenie programu

                    # Reakcja na 'n' - powrót do menu
                elif response == ord('n') or response == ord('N'):
                    stdscr.clear()
                    break  # Zakończenie pętli i powrót do menu głównego
        else:
            stdscr.clear()
            stdscr.addstr("Invalid option. Press any key to return.")
            while True:
                key = stdscr.getch()
                if key:
                    stdscr.clear()
                    break

            # Po każdej interakcji, program odświeża ekran
        stdscr.refresh()


# Uruchomienie programu curses
curses.wrapper(main)
