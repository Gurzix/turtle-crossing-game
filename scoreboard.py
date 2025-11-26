from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("black")
        self.hideturtle()
        self.penup()
        self.setposition(-270,270)
        self.score=0
        self.write(f"Twój wynik: {self.score}", align="left", font=FONT)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.write(f"Twój wynik: {self.score}", align="left", font=FONT)

    def game_over(self):
        self.setposition(0, 0)
        self.color("red")
        self.write(f"PRZEGRAŁEŚ !!!", align="center", font=FONT)