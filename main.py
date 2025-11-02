import random


class Cat:

    def __init__(self,name):
        self.name=name
        self.gladness=50
        self.progress=0
        self.alive=True

    def to_goout(self):
        print("Miyav miyav")
        self.progress+=0.12
        self.gladness-=5

    def to_sleep(self):
        print("Miyav miyav")
        self.gladness+=3

    def to_eat(self):
        print("Miyav miyav")
        self.gladness+=5
        self.progress-=0.1

    def is_alive(self):
        if self.progress<-0.5:
            print("Cast out")
            self.alive=False
        elif self.gladness<=0:
            print("Depression")
            self.alive=False
        elif self.progress>5:
            print("Passed externally")
            self.alive=False

    def end_of_day(self):
        print(f"Gladness={self.gladness}")
        print(f"Progress={self.progress}")

    def live(self,day):
        day=" Day "+str(day)+" of "+self.name+" life "
        print(f"day: {day}")
        live_cube=random.randint(1,3)
        if live_cube==1:
            self.to_goout()
        elif live_cube==2:
            self.to_sleep()
        elif live_cube==3:
            self.to_eat()
        self.end_of_day()
        self.is_alive()


Robert=Cat(name="Robert")

for day in range(365):
    if Robert.alive==False:
        break
    Robert.live(day)