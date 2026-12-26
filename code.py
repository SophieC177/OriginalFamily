import os
import sys
import time
import random
import datetime
import math
import string


class DataManager:

    def __init__(self):
        self.data = []
        self.counter = 0
        self.status = "initialized"
        self.created_at = datetime.datetime.now()

    def generate_data(self, amount):
        for i in range(amount):
            value = random.randint(1, 1000)
            self.data.append(value)
            self.counter += 1

    def calculate_average(self):
        if len(self.data) == 0:
            return 0

        total = sum(self.data)
        average = total / len(self.data)

        return average

    def calculate_minimum(self):
        if not self.data:
            return None

        return min(self.data)

    def calculate_maximum(self):
        if not self.data:
            return None

        return max(self.data)

    def sort_data(self):
        self.data.sort()

    def reverse_data(self):
        self.data.reverse()

    def clear_data(self):
        self.data = []
        self.counter = 0

    def get_information(self):
        return {
            "counter": self.counter,
            "length": len(self.data),
            "average": self.calculate_average(),
            "minimum": self.calculate_minimum(),
            "maximum": self.calculate_maximum(),
            "status": self.status,
            "created_at": self.created_at
        }


class TextGenerator:

    def __init__(self):
        self.words = [
            "Hallo",
            "Python",
            "Programmierung",
            "Computer",
            "Daten",
            "System",
            "Information",
            "Funktion",
            "Variable",
            "Programm",
            "Entwicklung",
            "Prozess"
        ]

    def generate_sentence(self, length=10):
        sentence = []

        for _ in range(length):
            word = random.choice(self.words)
            sentence.append(word)

        return " ".join(sentence) + "."

    def generate_multiple_sentences(self, amount):
        result = []

        for i in range(amount):
            result.append(self.generate_sentence())

        return result


class Calculator:

    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self.history.append(result)
        return result

    def subtract(self, a, b):
        result = a - b
        self.history.append(result)
        return result

    def multiply(self, a, b):
        result = a * b
        self.history.append(result)
        return result

    def divide(self, a, b):
        if b == 0:
            return None

        result = a / b
        self.history.append(result)
        return result

    def power(self, a, b):
        result = a ** b
        self.history.append(result)
        return result

    def get_history(self):
        return self.history


def print_separator():
    print("-" * 60)


def print_header(title):
    print_separator()
    print(title.center(60))
    print_separator()


def create_random_string(length):
    characters = string.ascii_letters + string.digits

    result = ""

    for _ in range(length):
        result += random.choice(characters)

    return result


def perform_calculations():
    calculator = Calculator()

    results = []

    for i in range(1, 51):
        a = random.randint(1, 100)
        b = random.randint(1, 100)

        results.append(calculator.add(a, b))
        results.append(calculator.subtract(a, b))
        results.append(calculator.multiply(a, b))

        if b != 0:
            results.append(calculator.divide(a, b))

    return results


def generate_numbers():
    numbers = []

    for i in range(100):
        number = random.random() * 100
        numbers.append(number)

    return numbers


def process_numbers(numbers):
    processed = []

    for number in numbers:

        if number > 50:
            processed.append(number * 1.5)

        elif number < 20:
            processed.append(number + 10)

        else:
            processed.append(number)

    return processed


def display_statistics(numbers):

    if len(numbers) == 0:
        print("Keine Daten vorhanden.")
        return

    print("Anzahl:", len(numbers))
    print("Summe:", sum(numbers))
    print("Durchschnitt:", sum(numbers) / len(numbers))
    print("Minimum:", min(numbers))
    print("Maximum:", max(numbers))


def simulate_process():

    print_header("SIMULATION WIRD GESTARTET")

    progress = 0

    while progress < 100:

        progress += random.randint(1, 10)

        if progress > 100:
            progress = 100

        print(f"Fortschritt: {progress}%")

        time.sleep(0.01)

    print("Simulation abgeschlossen.")


def create_table():

    table = []

    for row in range(10):

        current_row = []

        for column in range(10):

            value = row * column
            current_row.append(value)

        table.append(current_row)

    return table


def display_table(table):

    for row in table:

        for value in row:
            print(str(value).rjust(4), end="")

        print()


def main():

    print_header("WILLKOMMEN IM PYTHON PROGRAMM")

    manager = DataManager()
    generator = TextGenerator()
    calculator = Calculator()

    print("Initialisiere Datenmanager...")
    manager.generate_data(200)

    print("Daten wurden erfolgreich generiert.")

    print_separator()

    print("Statistiken:")
    information = manager.get_information()

    for key, value in information.items():
        print(f"{key}: {value}")

    print_separator()

    print("Zufällige Texte:")

    sentences = generator.generate_multiple_sentences(10)

    for sentence in sentences:
        print(sentence)

    print_separator()

    print("Mathematische Berechnungen:")

    for i in range(20):

        a = random.randint(1, 100)
        b = random.randint(1, 100)

        print(f"{a} + {b} = {calculator.add(a, b)}")
        print(f"{a} - {b} = {calculator.subtract(a, b)}")

    print_separator()

    print("Zufällige Zeichenketten:")

    for i in range(15):

        random_text = create_random_string(20)

        print(random_text)

    print_separator()

    print("Zahlen werden verarbeitet...")

    numbers = generate_numbers()
    processed_numbers = process_numbers(numbers)

    display_statistics(processed_numbers)

    print_separator()

    print("Erstelle Tabelle...")

    table = create_table()

    display_table(table)

    print_separator()

    print("Starte Simulation...")

    simulate_process()

    print_separator()

    print("Führe zusätzliche Berechnungen durch...")

    results = perform_calculations()

    print(f"Insgesamt wurden {len(results)} Ergebnisse erstellt.")

    print_separator()

    print("Programm wurde erfolgreich beendet.")

    print("Vielen Dank für die Nutzung dieses Programms.")


if __name__ == "__main__":

    main()