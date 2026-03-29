print("Программа запустилась")
from flask import Flask, render_template, redirect
import random

app = Flask(__name__)

days = ["Пн", "Вт", "Ср", "Чт", "Пт"]

courses = {

    "1 курс РПО": {
        "РПО1": {"Математика":2,"Физика":2,"Информатика":2,"Литература":1,"Химия":1,"Русский":1,"Английский":2,"История":1,"Физ-ра":1,"География":1},
        "РПО2": {"Математика":2,"Физика":2,"Информатика":2,"Литература":1,"Химия":1,"Русский":1,"Английский":2,"История":1,"Физ-ра":1,"География":1},
        "РПО3": {"Математика":2,"Физика":2,"Информатика":2,"Литература":1,"Химия":1,"Русский":1,"Английский":2,"История":1,"Физ-ра":1,"География":1}
    },

    "1 курс ГД": {
        "ГД1": {"Математика":1,"Физика":1,"Русский":1,"Литература":1,"Английский":2,"История":1,"Физ-ра":2,"Биология":1,"Информатика":2,"Обществознание":2},
        "ГД2": {"Математика":1,"Физика":1,"Русский":1,"Литература":1,"Английский":2,"История":1,"Физ-ра":2,"Биология":1,"Информатика":2,"Обществознание":2},
        "ГД3": {"Математика":1,"Физика":1,"Русский":1,"Литература":1,"Английский":2,"История":1,"Физ-ра":2,"Биология":1,"Информатика":2,"Обществознание":2}
    },

    "2 курс РПО": {
        "РПО1": {"История":1,"Английский":2,"Физ-ра":1,"Разработка модулей":4,"Тестирование":1,"Мобильные приложения":3,"C++":6},
        "РПО2": {"История":1,"Английский":2,"Физ-ра":1,"Разработка модулей":4,"Тестирование":1,"Мобильные приложения":3,"C++":6}
    },

    "2 курс ГД": {
        "ГД1": {"Рисунок":2,"Дизайн интерьера":3,"ТЗ дизайн":6,"Дизайн проектирование":7},
        "ГД2": {"Рисунок":2,"Дизайн интерьера":3,"ТЗ дизайн":6,"Дизайн проектирование":7}
    },

    "3 курс РПО": {
        "РПО": {"Английский":2,"Физ-ра":2,"HTML/CSS/JS":6,"Разработка ПО":2,"Инструменты":2,"Мат.моделирование":2,"Поддержка систем":2,"Качество систем":6}
    },

    "3 курс ГД": {
        "ГД": {"Английский":2,"Многостраничный дизайн":3,"Дизайн упаковки":5,"Maya 3D":2,"ZBrush":1,"Adobe Premiere":2,"Сборка дизайна":2}
    }
}

def generate_schedule(subjects):
    lessons = []
    for subject, count in subjects.items():
        lessons += [subject] * count

    random.shuffle(lessons)

    schedule = {day: [] for day in days}

    for lesson in lessons:
        placed = False

        for day in random.sample(days, len(days)):
            if len(schedule[day]) < 4 and lesson not in schedule[day]:
                schedule[day].append(lesson)
                placed = True
                break

        if not placed:
            for day in days:
                if len(schedule[day]) < 4:
                    schedule[day].append(lesson)
                    break

    return schedule


all_schedules = {}

def generate_all():
    global all_schedules
    all_schedules = {}

    for course in courses:
        for group in courses[course]:
            all_schedules[group] = generate_schedule(courses[course][group])

generate_all()


@app.route("/")
def index():
    return render_template("index.html", courses=courses)


@app.route("/group/<name>")
def group(name):
    return render_template("group.html", group=name, schedule=all_schedules[name])


@app.route("/generate")
def regenerate():
    generate_all()
    return redirect("/")