"""Main script of flashcards programm
    includes start menu of program
    and all functionalities of program"""

import cards_io_manager as cman
# import test_manager
# import cards_prior_del
# import test_manager
import curses
import time
import stat_manager as sman
import os
from datetime import datetime, timedelta


def continuing_script(stdscr):
    while True:
        key = stdscr.getch()
        if key:
            break
    return


def repetition_raport(accuracy, stdscr, material):
    date = datetime.now().date()
    if accuracy <= 33:
        stdscr.addstr(f"Your next repetition should be {date}\n")
    elif accuracy <= 50:
        stdscr.addstr("Your next repetition should be"
                      f" {date + timedelta(days=1)}\n")
    elif accuracy <= 70:
        stdscr.addstr("Your next repetition should be"
                      f" {date+timedelta(days=3)}\n")
    elif accuracy <= 90:
        stdscr.addstr("Your next repetition should be"
                      f" {date+timedelta(days=5)}\n")
    else:
        stdscr.addstr("Your next repetition should be"
                      f" {date+timedelta(days=7)}\n")
    stdscr.addstr("Press anything to continue.\n")
    continuing_script(stdscr)


def show_all_flashcards(cards_array, stdscr):
    for verse_counter in range((len(cards_array)//3)+1):
        section_number = verse_counter + 1
        for i in range(verse_counter*3, section_number*3):
            try:
                stdscr.addstr(f'{cards_array[i][0]} - {cards_array[i][1]}'
                              '; ')
            except IndexError:
                pass
        stdscr.addstr("\n")
    stdscr.refresh()


def importing_script(stdscr):
    stdscr.clear()
    stdscr.addstr("You can import flashcards only from\n"
                  "json format file.\n")
    stdscr.addstr("Input path to file you want import: ")
    stdscr.refresh()
    path = stdscr.getstr().decode('utf-8')
    # zmienna wprowadzona po to, by nie wywoływać import_flashcard za każdym
    # razem można też wymyśleć inny tryb osbługi błędów
    result = cman.import_flashcards(path)
    if result == 1:
        stdscr.addstr("Wrong name. Try again.\n"
                      "Press any key to continue.\n")
    elif result == 2:
        stdscr.addstr("Wrong type. Try again.\n"
                      "Press any key to continue.\n")
    else:
        stdscr.addstr("Flashcards imported!\n"
                      "Press any key to continue.\n")
    continuing_script(stdscr)
    stdscr.refresh()
    return


def exporting_script(stdscr):
    # działa, dodać jeszcze eksport wybranych fiszek (już jest)
    # dodać ifa z eksportem wszysktich fiszek naraz (jest)

    all_flashcards = cman.formatting_flashcards(
        cman.read_cards_from_file())
    all_flashcards_names = []
    all_flashcards_definitions = []
    for card in all_flashcards:
        all_flashcards_names.append(card[0])
        all_flashcards_definitions.append(card[1])
    new_flashcards = []
    stdscr.clear()
    stdscr.addstr("You can export flashcards only to\n"
                  "json format file.\n")
    stdscr.addstr("Input path to file you want export: ")
    stdscr.refresh()
    path = stdscr.getstr().decode('utf-8')
    stdscr.addstr("Input concepts of flashcards you want\n"
                  "to export. If you want to export all\n"
                  "flashcards input '*'.\n"
                  "Format of the input: (concept, concept, ...): ")
    ans = stdscr.getstr().decode('utf-8')
    if ans == '*':
        try:
            cman.export_flashcards(path)
        except FileNotFoundError:
            stdscr.addstr("Invalid filename. Press"
                          " anything to continue.\n")
            continuing_script(stdscr)
        return
    else:
        new_ans = ans.split(', ')
        cards = cman.read_cards_from_file()
        for name in new_ans:
            for card in cards:
                if card.name == name:
                    new_flashcards.append(card)
        try:
            cman.export_flashcards(path, new_flashcards)
        except FileNotFoundError:
            stdscr.addstr("Invalid filename. Press"
                          " anything to continue.\n")
            continuing_script(stdscr)
            return
        if cman.is_file_not_empty(path):
            stdscr.addstr("Flashcards exported!\n"
                          "Press any key to continue.\n")
            continuing_script(stdscr)
            stdscr.refresh()
        else:
            os.remove(path)
            stdscr.addstr("Exporting unsuccesful.\n"
                          "Press any key to try again.\n")
            continuing_script(stdscr)
            stdscr.refresh()
            # exporting_script(stdscr)
        return


def creating_script(stdscr):
    # Funkcja sprawna
    stdscr.clear()
    stdscr.addstr("Input concept: ")
    stdscr.refresh()
    concept = stdscr.getstr().decode('utf-8')
    stdscr.addstr("Input definition: ")
    stdscr.refresh()
    definition = stdscr.getstr().decode('utf-8')
    if not (cman.create_flashcard(concept, definition)):
        stdscr.addstr("\nFlashcard already exists! Press any key to try\n"
                      "again.\n")
        stdscr.addstr("Press B if you want to go back to menu.\n")
        stdscr.refresh()
        curses.noecho()
        while True:
            key = stdscr.getch()
            if key:
                break
        if key == ord('B') or key == ord('b'):
            return
    else:
        stdscr.clear()
        stdscr.addstr("Created a flashcard.\n")
        stdscr.addstr("Press any key to continue")
        continuing_script(stdscr)
        stdscr.refresh()
        return


def deleting_script(stdscr):
    # Funkcja sprawna
    stdscr.clear()
    stdscr.addstr("You may delete flashcard with concrete concept.\n")
    stdscr.addstr("Input concept: ")
    stdscr.refresh()
    concept = stdscr.getstr().decode('utf-8')
    if (cman.delate_flashcard(concept)) == "NotFound":
        stdscr.addstr("Flashcard doesn't exists! Press any key to try\n"
                      "again.\n")
        stdscr.addstr("Press B if you want to go back to menu.\n")
        stdscr.refresh()
        curses.noecho()
        while True:
            key = stdscr.getch()
            if key:
                curses.echo()
                break
        if key == ord("B") or key == ord("b"):
            return
        else:
            deleting_script(stdscr)
    else:
        stdscr.clear()
        stdscr.addstr("Deleted flashcard.\n")
        stdscr.addstr("Press any key to continue")
        continuing_script(stdscr)
        stdscr.refresh()
        return


def prioritizing_script(stdscr):
    # funkcja sprawna, rozważyć pracę na słowniku
    all_flashcards = cman.formatting_flashcards(
        cman.read_cards_from_file())
    all_flashcards_names = []
    all_flashcards_definitions = []
    for card in all_flashcards:
        all_flashcards_names.append(card[0])
        all_flashcards_definitions.append(card[1])
    new_flashcards = []
    stdscr.clear()
    stdscr.addstr("Input flashcards concepts you want to prioritize\n"
                  "Example: concept1, concept2, ...\n"
                  "Test will start right after that\n"
                  "These are all the flashcards: \n")
    show_all_flashcards(all_flashcards, stdscr)
    ans = stdscr.getstr().decode('utf-8')
    new_ans = ans.split(', ')
    try:
        for name in new_ans:
            ind = all_flashcards_names.index(name)
            data = (name, all_flashcards_definitions[ind])
            new_flashcards.append(data)
        return new_flashcards
    except ValueError:
        return 1


def test_module(stdscr, testing_material):
    # Funkcja sprawna
    start_test_time = time.time()
    accuracy_dict = {}
    stat_dict = {}
    for card in testing_material:
        stat_dict[card[0]] = 0
    working_tmaterial = testing_material
    test_counter = 1
    while working_tmaterial:
        i = 1
        material = working_tmaterial
        working_tmaterial = []
        for card in material:
            stat_dict[card[0]] += 1
            stdscr.clear()
            stdscr.addstr(f'{i}/{len(material)}\n')
            stdscr.addstr(f'{card[1]}\n')
            stdscr.refresh()
            ans = stdscr.getstr().decode('utf-8')
            if ans == card[0]:
                stdscr.addstr("Correct. Press anything to continue.\n")
                stdscr.addstr("Press B if you want to go back to menu.\n")
                stdscr.refresh()
                while True:
                    key = stdscr.getch()
                    if key:
                        break
                if key == ord('b') or key == ord('B'):
                    end_test_time = time.time()
                    test_time = end_test_time - start_test_time
                    test = sman.Tests(testing_material, stat_dict,
                                      accuracy_dict, test_time)
                    return test
            else:
                stdscr.addstr(f"Incorrect. Correct answer is {card[0]}.\n"
                              "Press anything to continue.\n")
                stdscr.addstr("Press B if you want to go back to menu.\n")
                stdscr.refresh()
                working_tmaterial.append(card)
                while True:
                    key = stdscr.getch()
                    if key:
                        break
                if key == ord('B') or key == ord('b'):
                    end_test_time = time.time()
                    test_time = end_test_time - start_test_time
                    test = sman.Tests(testing_material, stat_dict,
                                      accuracy_dict, test_time)
                    return test
            a = len(material)
            b = len(working_tmaterial)
            accuracy_dict[test_counter] = ((a - b) / a) * 100
            i += 1
        test_counter += 1
    stdscr.clear()

    stdscr.addstr("Gratulations! Learning is over!\n")
    end_test_time = time.time()
    repetition_raport(accuracy_dict[1], stdscr, testing_material)
    test_time = end_test_time - start_test_time
    stdscr.refresh()
    continuing_script(stdscr)
    test = sman.Tests(testing_material, stat_dict, accuracy_dict, test_time)
    return test


def main(stdscr):
    start_time = time.time()
    test_array = []
    stdscr.encoding = 'utf-8'
    # Wyłączenie wyświetlania wpisywanych znaków
    curses.noecho()
    while True:
        # Czyszczenie ekranu

        # Wyświetlenie menu
        stdscr.addstr("FLASHCARDS\n")
        stdscr.addstr(
            "Welcome to Flashcards program. Please choose an option:\n"
            "1: Flashcard manager.\n"
            "2: Plan a test\n"
            "3: View statistics\n"
            "(Q/q): Quit Flashcards\n")
        stdscr.refresh()
        while True:
            key = stdscr.getch()
            if key:
                break
        if key == ord('1'):
            # Bug z podwójnym kliknięciem, do naprawy
            while True:
                stdscr.clear()
                stdscr.addstr("You pressed 1! (Flashcard manager)\n")
                stdscr.addstr("1: Create a new flashcard\n"
                              "2: Delete a flashcard\n"
                              "3: Import flashcards.\n"
                              "4: Export flashcards.\n"
                              "5: Back to Main Menu\n")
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
                    curses.noecho()
                if key == ord("3"):
                    curses.echo()
                    importing_script(stdscr)
                    curses.noecho()
                if key == ord("4"):
                    curses.echo()
                    exporting_script(stdscr)
                    curses.noecho()
                if key == ord('5'):
                    break
        elif key == ord('2'):
            while True:
                stdscr.clear()
                stdscr.addstr("You pressed 2! (Plan a test)\n")
                stdscr.addstr("1: Run test with all flashcards\n"
                              "2: Prioritize flashcards\n"
                              "3: Back to Main Menu\n")
                stdscr.refresh()
                while True:
                    key = stdscr.getch()
                    if key:
                        stdscr.clear()
                        break
                if key == ord('1'):
                    curses.echo()
                    try:
                        test_array.append(
                            test_module(
                                stdscr, cman.formatting_flashcards(
                                    cman.read_cards_from_file()
                                )
                            )
                        )
                        curses.noecho()
                    except TypeError:
                        stdscr.addstr("No flashcards in file.\n"
                                      "Press any key to continue")
                        continuing_script(stdscr)
                if key == ord('2'):
                    curses.echo()
                    try:
                        data = prioritizing_script(stdscr)
                    except TypeError:
                        stdscr.addstr("No flashcards in file\n"
                                      "Press any key to continue")
                        continuing_script(stdscr)
                        stdscr.clear()
                        break
                    while type(data) is int:
                        if data == 1:
                            stdscr.addstr("Invalid format. Press any key to"
                                          " try again.")
                            continuing_script(stdscr)
                            data = prioritizing_script(stdscr)
                    test_array.append(test_module(stdscr, data))
                    curses.noecho
                if key == ord('3'):
                    break
        elif key == ord('3'):
            stdscr.clear()
            stdscr.addstr("You pressed 3! (View statistics)\n")
            end_time = time.time()
            elapsed_time = end_time - start_time
            minutes = int(elapsed_time // 60)
            seconds = int(elapsed_time % 60)
            stdscr.addstr(f'Total using time: {minutes} minutes'
                          f' {seconds} seconds.\n')
            stdscr.refresh()
            if len(test_array) == 0:
                stdscr.addstr("Execute test so you can watch stats."
                              " Press any key to go back.\n")
                continuing_script(stdscr)
                stdscr.clear()
            else:
                while True:
                    stdscr.addstr(f'Tests executed: {len(test_array)}\n')
                    stdscr.addstr('Input nummber of test: ')
                    curses.echo()
                    try:
                        ans = int(stdscr.getstr().decode('utf-8'))
                        if ans == 0:
                            raise ValueError
                        break
                    except ValueError:
                        stdscr.addstr("Invalid option. Press any key to"
                                      " continue.")
                        continuing_script(stdscr)
                while True:
                    try:
                        test = test_array[ans-1]
                        break
                    except IndexError:
                        stdscr.addstr("Invalid test number.\n"
                                      "Press any key to try again.\n")
                        continuing_script(stdscr)
                stdscr.clear()
                stdscr.addstr(f'Test number {ans}.\n')
                test.show_time(stdscr)
                stdscr.addstr("1. Show accuracy graph.\n"
                              "2. Show attempts graph.\n")
                curses.noecho()
                while True:
                    while True:
                        key = stdscr.getch()
                        if key:
                            break
                    if key == ord('1'):
                        test.show_accuracy(ans)
                        stdscr.clear()
                        break
                    elif key == ord('2'):
                        test.show_stat(ans)
                        stdscr.clear()
                        break
                    else:
                        stdscr.addstr("Invalid input. Try again.\n")
                        continuing_script(stdscr)
        elif key == ord('q') or key == ord("Q"):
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
            continuing_script(stdscr)
            stdscr.clear()

            # Po każdej interakcji, program odświeża ekran
        stdscr.refresh()


# Uruchomienie programu curses
curses.wrapper(main)
