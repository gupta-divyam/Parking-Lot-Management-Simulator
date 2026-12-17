sizes = {"S": "Small", "M": "Medium", "L": "Large"}
vehicles = {"1": "Motorcycle", "2": "Car", "3": "Truck"}
fits = {"Motorcycle": "SML", "Car": "ML", "Truck": "L"}


def make(s, m, l):
    lot = {}

    for size, n in zip(sizes, (s, m, l)):
        for i in range(1, n + 1):
            lot[f"{size}{i}"] = None

    return lot


def find(lot, plate):
    for spot, car in lot.items():
        if car and car[0] == plate:
            return spot

    return None


def park(lot, plate, kind):
    plate = plate.strip().upper()

    if not plate:
        return "Enter a plate number."

    spot = find(lot, plate)

    if spot is not None:
        return f"{plate} is already parked in {spot}."

    for size in fits[kind]:
        for spot, car in lot.items():
            if spot[0] == size and car is None:
                lot[spot] = (plate, kind)
                return f"{kind} {plate} parked in {spot}."

    return f"No suitable space for {kind.lower()} {plate}."


def remove(lot, plate):
    plate = plate.strip().upper()
    spot = find(lot, plate)

    if spot is None:
        return "Plate not found."

    lot[spot] = None
    return f"{plate} left {spot}."


def show(lot):
    print("\nSpace       Used   Free   Total   Occupancy")

    for size, name in list(sizes.items()) + [("", "All")]:
        total = 0
        used = 0

        for spot, car in lot.items():
            if spot.startswith(size):
                total += 1
                if car:
                    used += 1

        free = total - used
        rate = f"{used / total:.1%}" if total else "-"

        print(f"{name:<10}{used:>6}{free:>7}{total:>8}{rate:>12}")


def ask(msg):
    while True:
        try:
            n = int(input(msg))
            if 0 <= n <= 1000:
                return n
        except ValueError:
            pass

        print("Enter a whole number from 0 to 1000.")


def main():
    print("Parking Lot Management System")

    while True:
        s = ask("Small spaces (0-1000): ")
        m = ask("Medium spaces (0-1000): ")
        l = ask("Large spaces (0-1000): ")

        if s + m + l > 0:
            break

        print("The lot needs at least one space.")

    lot = make(s, m, l)
    show(lot)

    while True:
        print("\n1. Park")
        print("2. Depart")
        print("3. View lot")
        print("4. Quit")

        ch = input("Choice: ").strip()

        if ch == "1":
            kind = input("1. Motorcycle   2. Car   3. Truck: ").strip()

            if kind not in vehicles:
                print("Unknown vehicle type.")
                continue

            plate = input("Plate: ")
            print(park(lot, plate, vehicles[kind]))

        elif ch == "2":
            plate = input("Plate: ")
            print(remove(lot, plate))

        elif ch == "3":
            for spot, car in lot.items():
                if car:
                    plate, kind = car
                    print(f"{spot}: {kind} {plate}")
                else:
                    print(f"{spot}: Free")

        elif ch == "4":
            break

        else:
            print("Choose a number from 1 to 4.")
            continue

        show(lot)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
