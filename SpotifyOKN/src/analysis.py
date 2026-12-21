from load_data import read_file


def get_average(numbers):
    total = 0

    for number in numbers:
        total += number

    return total / len(numbers)


def get_genres(data):
    sums = {}
    counts = {}

    for row in data:
        genre = row["playlist_genre"]
        popularity = float(row["track_popularity"])

        if genre not in sums:
            sums[genre] = 0
            counts[genre] = 0

        sums[genre] += popularity
        counts[genre] += 1

    averages = {}

    for genre in sums:
        averages[genre] = sums[genre] / counts[genre]

    best_genre = ""
    best_value = 0

    for genre in averages:
        if averages[genre] > best_value:
            best_value = averages[genre]
            best_genre = genre

    return best_genre, best_value, averages


def get_years(data):
    sums = {}
    counts = {}

    for row in data:
        year = row["release_year"]
        popularity = float(row["track_popularity"])

        if year not in sums:
            sums[year] = 0
            counts[year] = 0

        sums[year] += popularity
        counts[year] += 1

    averages = {}

    for year in sums:
        averages[year] = sums[year] / counts[year]

    return averages


def get_duration(data):
    total = 0

    for row in data:
        total += float(row["duration_ms"]) / 60000

    return total / len(data)


data = read_file()

popularity = []

for row in data:
    popularity.append(float(row["track_popularity"]))

average = get_average(popularity)

best_genre, best_value, genres = get_genres(data)

years = get_years(data)

duration = get_duration(data)


with open("../results/answers.txt", "w", encoding="utf-8") as file:

    print("Количество строк:", len(data))
    file.write("Количество строк: " + str(len(data)) + "\n")

    print("Средняя популярность:", round(average, 2))
    file.write("Средняя популярность: " + str(round(average, 2)) + "\n")

    print("Самый популярный жанр:", best_genre)
    file.write("Самый популярный жанр: " + best_genre + "\n")

    print("\nПопулярность по годам:")
    file.write("\nПопулярность по годам:\n")

    for year in sorted(years):
        print(year, round(years[year], 2))
        file.write(str(year) + ": " + str(round(years[year], 2)) + "\n")

    print("\nСравнение Pop и Rock:")
    print("Pop:", round(genres["pop"], 2))
    print("Rock:", round(genres["rock"], 2))

    file.write("\nPop: " + str(round(genres["pop"], 2)) + "\n")
    file.write("Rock: " + str(round(genres["rock"], 2)) + "\n")

    print("\nСредняя длительность:", round(duration, 2), "минут")
    file.write("Средняя длительность: " + str(round(duration, 2)) + " минут\n")

print("\nРезультаты сохранены в results/answers.txt")


import numpy as np

values = []

for row in data:
    values.append(float(row["track_popularity"]))

values = np.array(values)

print("\nNumPy:")
print("Размер массива:", values.shape)
print("Среднее:", values.mean())
print("Максимум:", values.max())

above_average = values[values > values.mean()]

print("Выше среднего:", len(above_average))


table = []

for row in data:
    table.append([
        float(row["danceability"]),
        float(row["energy"])
    ])

table = np.array(table)

print("\nТаблица:")
print("Размер:", table.shape)
print(table[:3, :2])

import matplotlib.pyplot as plt
import os

os.makedirs("../charts", exist_ok=True)

years_list = sorted(int(year) for year in years)
popularity_list = []

for year in years_list:
    popularity_list.append(years[str(year)])

plt.figure(figsize=(10, 5))
plt.plot(years_list, popularity_list, marker="o")

plt.title("Popularity by Year")
plt.xlabel("Year")
plt.ylabel("Average Popularity")

plt.xticks(range(1960, 2021, 10))
plt.grid()

plt.tight_layout()
plt.savefig("../charts/popularity_by_year.png")
plt.close()


genre_list = list(genres.keys())
genre_values = list(genres.values())

plt.figure()
plt.bar(genre_list, genre_values)
plt.title("Popularity by Genre")
plt.xlabel("Genre")
plt.ylabel("Average Popularity")
plt.ylim(bottom=0)
plt.savefig("../charts/popularity_by_genre.png")
plt.close()


plt.figure()
plt.hist(popularity, bins=20)
plt.title("Popularity Distribution")
plt.xlabel("Popularity")
plt.ylabel("Number of Tracks")
plt.savefig("../charts/popularity_distribution.png")
plt.close()


danceability = []
energy = []

for row in data:
    danceability.append(float(row["danceability"]))
    energy.append(float(row["energy"]))

plt.figure()
plt.scatter(danceability, energy)
plt.title("Danceability and Energy")
plt.xlabel("Danceability")
plt.ylabel("Energy")
plt.savefig("../charts/danceability_energy.png")
plt.close()

print("\nВсе 4 графика сохранены в папке charts")