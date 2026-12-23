import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.plot(days, visitors, marker = 'o')

plt.title('Посещения библиотеки за неделю')
plt.grid(True)

plt.savefig('charts/01_library.png')

#plt.show()
plt.close()

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots()

bars = ax.bar(courses, students)
ax.bar_label(bars)

plt.title('Запись на факультеты')
plt.xlabel('Факультативы')
plt.ylabel('Студенты, чел.')
plt.ylim(0, 40)

plt.savefig('charts/02_courses.png')
#plt.show()
plt.close()

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.title('Время на дорогу до университета')
plt.xlabel('Время, мин')
plt.ylabel('Число студентов')

plt.hist(travel_minutes, bins=6)
plt.grid(axis='y')
#plt.show()

plt.savefig('charts/03_travel_time.png')
plt.close()

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.title('Подготовка и результат теста')
plt.xlabel('Подготовка часы')
plt.ylabel('Баллы')

plt.scatter(study_hours, test_score, s=70, alpha=0.7)
#plt.show()

plt.savefig('charts/04_study_score.png')
plt.close()

fig, axes = plt.subplots(1, 2, figsize=(12, 4))

plt.title('Данные студенческого кампуса')
axes[0].plot(days, visitors, marker = 'o')
axes[1].bar(courses, students)

#plt.show()
plt.savefig('charts/05_two_panels.png')