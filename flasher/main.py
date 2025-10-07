from core import Flashcard, CardDeck, Quiz, QuestionManager

from kivy.app import App
from kivy.uix.button import Button, Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput

from kivy.utils import platform
if platform == "android":
    from android.permissions import request_permissions, Permission
    request_permissions([Permission.READ_EXTERNAL_STORAGE, Permission.WRITE_EXTERNAL_STORAGE])


class MainApp(App):

    def set_quiz(self, quiz:Quiz):
        self.quiz = quiz
        self.state = "menuState"

    def set_question_man(self, question_man:QuestionManager):
        self.question_man = question_man
        self.state = "menuState"

    def update_score_text(self):
        
        total_n_questions = len(self.quiz.deck) + len(self.quiz.correct_deck) + len(self.quiz.incorrect_deck)

        if (len(self.quiz.correct_deck) + len(self.quiz.incorrect_deck)) > 0:
            correct_percent = 100.0 * len(quiz.correct_deck) / (len(self.quiz.correct_deck) + len(self.quiz.incorrect_deck))
        else:
            correct_percent = 0.0
        score_str = f"{total_n_questions - len(quiz.deck)} / {total_n_questions}\ncorrect: {len(quiz.correct_deck)} - incorrect: {len(quiz.incorrect_deck)}\nscore: {correct_percent:.1f}%"
        
        self.score_label.text = score_str

    def update_question_text(self):

        self.question_label.text = str(self.current_card.question)
        self.question_label.texture_update()
        self.question_label.halign = "center"
        self.question_label.size = self.question_label.texture_size
        self.question_label.text_size = self.question_label.width, None
        
        self.answer_label.text = str(self.current_card.answer)
        self.answer_label.texture_update()
        self.answer_label.halign = "center"
        self.answer_label.size = self.answer_label.texture_size
        self.answer_label.text_size = self.answer_label.width, None

    def build(self):
    
        self.layout = BoxLayout(padding=10, orientation="vertical")


        self.restart_button = Button(text='Restart',
                        size_hint=(.8, 0.2),
                        pos_hint={'center_x': .5, 'center_y': .2})
        
        self.restart_button.bind(on_press=self.on_restart)

        self.question_field = TextInput(hint_text="question")
        
        self.answer_field = TextInput(hint_text="answer")

        self.woohoo_button = Button(text='WOOHOO!! You did it!!!',
                        size_hint=(.8, 1.0),
                        pos_hint={'center_x': .5, 'center_y': .5})
        
        self.woohoo_button.bind(on_press=self.on_restart)

        self.add_question_button = Button(text="+ Add question",
                                          size_hint = (0.8, 0.2),
                                          pos_hint={"center_x": 0.5, "center_y": 0.8})
        
        self.add_question_button.bind(on_press=self.on_add_question)

        self.confirm_question_button = Button(text="Confirm",
                                          size_hint = (0.8, 0.2),
                                          pos_hint={"center_x": 0.5, "center_y": 0.2})
        
        self.confirm_question_button.bind(on_press=self.on_confirm_question)

        self.restart_incorrect_button = Button(text='Restart with incorrect answers',
                        size_hint=(.8, 0.8),
                        pos_hint={'center_x': .5, 'center_y': .2})
        
        self.restart_incorrect_button.bind(on_press=self.on_restart_incorrect)
        
        self.resume_button = Button(text='Resume',
                        size_hint=(.8, 0.2),
                        pos_hint={'center_x': .5, 'center_y': .7})
        
        self.resume_button.bind(on_press=self.on_resume)

        self.score_label = Label(text='SCORE',
                    size_hint=(0.7, 1.0),
                    pos_hint={'center_x': .35, 'center_y': 0.5})
        
        self.menu_button = Button(text='menu',
                                  size_hint=(0.3, 1.0),
                                  pos_hint={"center_x":0.85, "center_y": 0.5})
        
        self.menu_button.bind(on_press=self.on_menu_button)
        
        self.header_layout = BoxLayout(padding=0, orientation="horizontal",
                              size_hint=(1.0, 0.1),
                              pos_hint={"center_x":0.5, "center_y": 0.9})
        
        self.header_layout.add_widget(self.score_label)
        self.header_layout.add_widget(self.menu_button)
        
        self.question_label = Label(text='QUESTION',
                    size_hint=(0.7, .3),
                    pos_hint={'center_x': .5, 'center_y': .8})
            
        self.answer_label = Label(text='ANSWER',
                    size_hint=(.7, .3),
                    pos_hint={'center_x': .5, 'center_y': .5})
        
        self.buttons_layout = BoxLayout(padding=0, orientation="horizontal", size_hint=(1.0, 0.25), pos_hint={'center_x': .5, 'center_y': .25})

        self.incorrect_button = Button(text='INCORRECT',
                        size_hint=(.5, 1.0),
                        pos_hint={'center_x': .25, 'center_y': .5},
                        background_color=[1,0,0,1])
        
        self.correct_button = Button(text='CORRECT',
                        size_hint=(.5, 1.0),
                        pos_hint={'center_x': .75, 'center_y': .5},
                        background_color=[0,1,0,1])
        
        self.show_answer_button = Button(text='Show Answer',
                                         size_hint = (1.0, 1.0),
                                         pos_hint={'center_x': .5, 'center_y': .5})

        self.incorrect_button.bind(on_press=self.on_incorrect_answer)
        self.correct_button.bind(on_press=self.on_correct_answer)
        self.show_answer_button.bind(on_press=self.on_reveal_answer)

        self.update_layout()

        return self.layout

    def on_correct_answer(self, instance):

        self.quiz.correct_deck.add_card(self.current_card)
        self.quiz.deck.remove_card(self.current_card)
        
        if len(self.quiz.deck) > 0:
            self.current_card = self.quiz.deck.draw()
            self.update_question_text()

        self.update_score_text()

        print('You got a correct answer!')
        self.state = "questionState"

        self.quiz.save_state("state.json")

        self.update_layout()

    def on_incorrect_answer(self, instance):

        self.quiz.incorrect_deck.add_card(self.current_card)
        self.quiz.deck.remove_card(self.current_card)

        if len(self.quiz.deck) > 0:
            self.current_card = self.quiz.deck.draw()
            self.update_question_text()

        self.update_question_text()
        self.update_score_text()
        
        print('You got an incorrect answer :(')
        self.state = "questionState"

        self.quiz.save_state("state.json")

        self.update_layout()

    def on_reveal_answer(self, instance):
        
        print("revealing answer!!")

        self.state = "answerState"

        self.update_layout()

    def on_menu_button(self, instance):
        
        print("opening menu")

        self.quiz.save_state("state.json")

        self.state = "menuState"

        self.update_layout()

    def on_restart(self, instance):

        print("restarting")

        self.quiz.initialise_state("questions.json", None)
        
        self.current_card = self.quiz.deck.draw()

        self.state = "questionState"

        self.quiz.save_state("state.json")

        self.update_layout()

    def on_restart_incorrect(self, instance):

        print("Restarting with incorrect answers")

        self.quiz.deck = quiz.incorrect_deck
        self.quiz.deck.shuffle()
        self.quiz.correct_deck = CardDeck()
        self.quiz.incorrect_deck = CardDeck()

        self.current_card = self.quiz.deck.draw()

        self.state = "questionState"

        self.quiz.save_state("state.json")

        self.update_layout()

    def on_resume(self, instance):

        print("resuming")

        self.quiz.load_state("state.json")

        self.current_card = self.quiz.deck.draw()
        
        self.state = "questionState"

        self.update_layout()

    def on_add_question(self, instance):

        self.state = "addQuestionState"

        self.update_layout()

    def on_confirm_question(self, instance):

        if self.question_field.text == "" or self.answer_field.text == "":

            self.question_field.hint_text = "PLEASE ADD A QUESTION!"
            self.answer_field.hint_text = "PLEASE ADD AN ANSWER!"
            
            return
        
        print(f"adding question :: Q. {self.question_field.text} :: A. {self.answer_field.text}")
        self.question_man.add_question(self.question_field.text, self.answer_field.text)
        self.question_man.save_questions()
        self.state = "menuState"

        self.question_field.hint_text = "question"
        self.answer_field.hint_text = "answer"

        self.update_layout()
        
    def update_layout(self):

        self.layout.clear_widgets()
        self.buttons_layout.clear_widgets()

        if self.quiz.deck is not None and len(self.quiz.deck) == 0:
            self.state = "endQuizState"

        if self.state == "answerState":

            self.update_question_text()
            self.update_score_text()

            self.answer_label.text = str(self.current_card.answer)
            
            self.buttons_layout.add_widget(self.incorrect_button)
            self.buttons_layout.add_widget(self.correct_button)

            self.layout.add_widget(self.header_layout)
            self.layout.add_widget(self.question_label)
            self.layout.add_widget(self.answer_label)
            self.layout.add_widget(self.buttons_layout)

        elif self.state == "questionState":

            self.update_question_text()
            self.update_score_text()

            self.answer_label.text = ""

            self.buttons_layout.add_widget(self.show_answer_button)

            self.layout.add_widget(self.header_layout)
            self.layout.add_widget(self.question_label)
            self.layout.add_widget(self.answer_label)
            self.layout.add_widget(self.buttons_layout)

        elif self.state == "menuState":
            
            self.layout.add_widget(self.restart_button)

            self.layout.add_widget(self.add_question_button)

            self.layout.add_widget(self.resume_button)

        elif self.state == "endQuizState":

            if len(self.quiz.incorrect_deck) == 0:
                
                self.layout.add_widget(self.woohoo_button)

            else:
                self.layout.add_widget(self.restart_button)

                self.layout.add_widget(self.restart_incorrect_button)

        elif self.state == "addQuestionState":

            self.layout.add_widget(self.question_field)
            self.layout.add_widget(self.answer_field)
            self.layout.add_widget(self.confirm_question_button)

        else: 
            raise ValueError(f"BAD STATE!!!! ({self.state})")
            
if __name__ == '__main__':
    
    quiz = Quiz()
    question_man = QuestionManager("questions.json")
    question_man.read_questions()

    app = MainApp()
    app.set_quiz(quiz)
    app.set_question_man(question_man)
    app.run()