from datetime import date
import json
from tabulate import tabulate
import sys


class Habit:
    def __init__(self):
        self.data = self.load()

    # done
    def load(self):
        try:
            with open("habits.json", "r") as file:

                data = json.load(file)
                return data
        except FileNotFoundError:
            self.save()
            self.load()
        except json.JSONDecodeError:
            data = []
            return data

    # done
    def save(self, exists=True):
        with open("habits.json", "w") as file:
            if exists:
                json.dump(self.data, file)

    def add(self):
        name = input("Habit name: ").lower().strip()
        frequency = input("Daily/weekly?\n").lower().strip()
        frequency = validate_frequency(frequency)
        habit = {
            "name": name,
            "frequency": frequency,
            "streak": 0,
            "activity": None,
            "activity_week": None,
        }
        self.data.append(habit)
        self.save()

    def log(self):
        temp = []
        for i, habit in enumerate(self.data):
            temp_data = {"№": f"[{i+1}]", "Habit": habit["name"]}
            temp.append(temp_data)
        print(tabulate(temp, headers="keys", tablefmt="rounded_grid"))

        log_index = input("Which habit did you complete > ")
        log_index = int(log_index) - 1

        if not self.vali_habit(log_index):
            raise TypeError("This habbit is already done")
        self.add_streak(log_index)
        self.add_activity(log_index)
        self.save()

    def view(self):
        temp = []
        for habit in self.data:
            tempo = habit['activity']
            if tempo != None:
                tempo = date.fromisoformat(tempo)
                tempo = tempo.strftime("%d/%m/%Y")
            
            temp_data = {
                "Habit": habit["name"].title(),
                "Streak": habit["streak"],
                "activity": tempo,
            }
            temp.append(temp_data)
        print(tabulate(temp, headers="keys", tablefmt="rounded_grid"))

    def vali_habit(self, habit):
        habit = int(habit)
        if self.data[habit]["activity"] == None:
            return True
        elif self.data[habit]["frequency"] == "d":
            if not self.data[habit]["activity"] == str(date.today()):
                return True
            return False
        elif self.data[habit]["frequency"] == "w":
            if (not self.data[habit]["activity_week"] == date.isocalendar(date.today()).week):
                return True
            return False

    def add_streak(self, userchoice):
        if self.data[userchoice]["activity"] == None:
            self.add_activity(userchoice)
            self.data[userchoice]["streak"] = 1

        elif self.data[userchoice]["frequency"] == "d":
            difference = date.today() - date.fromisoformat(self.data[userchoice]["activity"])
            if difference.days == 1:
                self.data[userchoice]["streak"] += 1
            elif difference.days > 1:
                self.data[userchoice]["streak"] = 1
        elif self.data[userchoice]["frequency"] == "w":
            difference = date.isocalendar(date.today()).week - int(self.data[userchoice]["activity_week"])
            if difference == 1:
                self.data[userchoice]["streak"] += 1
            elif difference > 1:
                self.data[userchoice]["streak"] = 1

    def add_activity(self, userchoice):
        self.data[userchoice]["activity"] = str(date.today())
        self.data[userchoice]["activity_week"] = date.isocalendar(date.today()).week


def get_input(habit):
    inp = [
        ["[1] |    Add habit"],
        ["[2] |    Log habit"],
        ["[3] |    View habits"],
        ["[4] |    Quit"],
    ]
    print(tabulate(inp, tablefmt="rounded_grid"))
    choice = input()
    match choice:
        case "1":
            return habit.add()
        case "2":
            return habit.log()
        case "3":
            return habit.view()
        case "4":
            sys.exit()


def validate_frequency(freq):
    if freq == "daily" or freq == "day" or freq == "d" or freq == "1":
        return "d"
    elif freq == "week" or freq == "week" or freq == "w" or freq == "2":
        return "w"
    else:
        raise TypeError("Mistype")


def main():
    habit = Habit()
    while True:
        get_input(habit)


if __name__ == "__main__":
    main()
