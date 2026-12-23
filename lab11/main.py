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
plt.bar(courses, students)
plt.savefig('charts/02_library.png')
plt.show()

