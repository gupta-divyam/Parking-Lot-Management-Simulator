# Parking Lot Management Simulator

A Python command-line simulation of a parking lot with small, medium, and large spaces. It lets you park vehicles, record departures, and monitor how full the lot is.

## Features

- Set the capacity for small, medium, and large parking spaces.
- Park motorcycles, cars, and trucks using a vehicle registration number.
- Assign the smallest available space suitable for each vehicle type.
- Prevent the same registration number from being parked twice.
- Release spaces when vehicles leave.
- View individual spaces and occupancy statistics for each size.

## Getting started

Requires Python 3.8 or later. No third-party packages are needed.

```bash
python3 main.py
```

Enter the number of spaces in each category, then follow the numbered menu. All spaces start empty.

## Notes

Motorcycles can use any space, cars need medium or large spaces, and trucks need large spaces. This is a simulation: it does not save the parking lot between runs or handle payments.

## Project background

A Python practice project focused on functions, dictionaries, validation, and a simple interactive menu.
