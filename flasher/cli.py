import argparse
import sys
import os
import shutil

from core import Flashcard, CardDeck, Quiz


def run(quiz, save_file_name:str):

    initial_deck_size = len(quiz.deck) + len(quiz.correct_deck) + len(quiz.incorrect_deck)

    while len(quiz.deck) > 0:

        card = quiz.deck.draw()

        print( "###################################################")
        print(f"######## {initial_deck_size - len(quiz.deck)} / {initial_deck_size} ::: correct: {len(quiz.correct_deck)} ::: incorrect: {len(quiz.incorrect_deck)}")
        print( "###################################################")

        print(card.question)

        input("Enter to show answer\n")

        print(card.answer)

        while True:
            user_inp = input("How did you do? \033[38;5;196mIncorrect x \033[38;5;82mCorrect: c \033[0m\n")

            if user_inp == "x":

                quiz.incorrect_deck.add_card(card)
                quiz.deck.remove_card(card)
                break
            
            elif user_inp == "c":
                
                quiz.correct_deck.add_card(card)
                quiz.deck.remove_card(card)
                break
        
        quiz.save_state(save_file_name)
        
    if len(quiz.correct_deck) + len(quiz.incorrect_deck) == 0:
        print("You're all done!!!")
        exit(0)
        
    print(f"Got {len(quiz.correct_deck)} out of {len(quiz.correct_deck) + len(quiz.incorrect_deck)} ({100.0 * len(quiz.correct_deck) / (len(quiz.correct_deck) + len(quiz.incorrect_deck)):.2f}%) right! Well done I love you <3")

    return quiz.correct_deck, quiz.incorrect_deck

if __name__ == "__main__":

    arg_parser = argparse.ArgumentParser("flashkyles")
    arg_parser.add_argument("--card-data",   type=str, required=True, help="json file containing flashcard data")
    arg_parser.add_argument("--save-file",   type=str, required=False, default="save.json", help="Name of file to save / load progress")
    arg_parser.add_argument("--n-questions", type=int, required=False, default=None)

    args = arg_parser.parse_args(sys.argv[1:])
    
    print(f"Getting flashcard data from file {args.card_data}")
    
    quiz = Quiz()

    if os.path.isfile(args.save_file):
        while True:
            inp = input(f"Found save file {args.save_file}. Do you want to continue where you left off? [y/n]")

            if inp == "y":
                quiz.load_state(args.save_file)
                break

            elif inp == "n":
                shutil.copy(args.save_file, f"{args.save_file}.bak")
                quiz.initialise_state(args.card_data, args.n_questions)
                break

    else:

        quiz.initialise_state(args.card_data)

    while True:
    
        run(quiz, args.save_file)

        while True:
            inp = input("go again? y/n\n")
            
            if inp == "y":
                quiz.deck = quiz.incorrect_deck
                quiz.deck.shuffle()
                quiz.correct_deck = CardDeck()
                quiz.incorrect_deck = CardDeck()
                break

            elif inp == "n":
                exit(0)
