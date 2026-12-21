import csv

def read_file():
    with open("../data/source.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return data


if __name__ == "__main__":
    data = read_file()

    print("Файл прочитан!")
    print("Количество строк:", len(data))

    print("\nСтолбцы:")
    for name in data[0]:
        print(name)

    print("\nПервые 3 песни:")
    for i in range(3):
        print(data[i]["track_name"], "-", data[i]["track_artist"])