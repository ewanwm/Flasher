import typing
import random
import json
import shutil

class Flashcard:

    def __init__(self, question:str, answer:str):

        self.question = question
        self.answer = answer

class CardDeck:

    def __init__(self, cards:typing.List[Flashcard] = None):

        self.cards:typing.List[Flashcard] = []

        if cards is not None:
            self.cards = cards

    def __len__(self):

        return len(self.cards)


    def shuffle(self):

        random.shuffle(self.cards)

    def draw(self) -> Flashcard:

        return self.cards[0]


    def add_card(self, card:Flashcard):

        self.cards.append(card)


    def remove_card(self, card:Flashcard):

        if card in self.cards:
            self.cards.remove(card)

        else:
            print(f"ERROR: trying to remove card {card} from deck but it isn't there!!")


    @staticmethod
    def from_json(json_data) -> 'CardDeck':
        
        cards = []

        for dat in json_data:

            cards.append(Flashcard(dat["question"], dat["answer"]))

        return CardDeck(cards)


    def to_json(self) -> dict:

        data = []
        
        for card in self.cards:

            data.append({"question": card.question, "answer": card.answer})

        return data
    
class QuestionManager:

    def __init__(self, question_file:str):

        self.question_file = question_file
        self.deck = None

    def read_questions(self):

        questions_json = None
        with open(self.question_file, "r") as file:
            questions_json = json.load(file)

        self.deck = CardDeck.from_json(questions_json)
    
    def save_questions(self):

        self.create_backup()

        with open(self.question_file, "w") as out_file:

            json.dump(self.deck.to_json(), out_file, indent=4)

    def add_question(self, question_text:str, answer_text:str):

        self.deck.add_card(Flashcard(question=question_text, answer=answer_text))

    def create_backup(self):

        shutil.copy(self.question_file, f"{self.question_file}.bak")

    def restore_backup(self):

        shutil.copy(f"{self.question_file}.bak", self.question_file)
        
class Quiz:

    def __init__(self):

        self.deck: CardDeck = None
        self.correct_deck: CardDeck = None
        self.incorrect_deck: CardDeck = None

    def save_state(self, save_file:str):

        with open(save_file, "w") as out_file:

            json.dump({"deck":self.deck.to_json(), "correct":self.correct_deck.to_json(), "incorrect":self.incorrect_deck.to_json()}, out_file, indent=4)

    def initialise_state(self, card_data_file:str, max_n_questions):
        
        questions_json = None
        with open(card_data_file) as file:
            questions_json = json.load(file)

        print(f"Found {len(questions_json)} questions in data file")

        if max_n_questions is not None and max_n_questions < len(questions_json):
            print(f"only using the first {max_n_questions} of them")
            questions_json = questions_json[:max_n_questions]

        self.deck = CardDeck.from_json(questions_json)
        self.correct_deck = CardDeck()
        self.incorrect_deck = CardDeck()

        self.deck.shuffle()

    def load_state(self, save_file:str):
        
        state_json = None
        with open(save_file) as file:
            state_json = json.load(file)

        print(f"save file loaded ::: Deck size: {len(state_json['deck'])} :: correct: {len(state_json['correct'])} :: incorrect: {len(state_json['incorrect'])}")

        self.deck = CardDeck.from_json(state_json["deck"])
        self.correct_deck = CardDeck.from_json(state_json["correct"])
        self.incorrect_deck = CardDeck.from_json(state_json["incorrect"])
