"""
Highridge Construction Company - Weekly Payment Processing System
Author: [Nwachukw Chinedu Wiloliams]
Course: [Programming in Python and R]
Assignment: Module 1 Assignment

Description:
This program dynamically creates a list of 400 workers, processes their weekly
payment slips, assigns employee levels based on salary and gender, and saves
the payment slips to a text file.

Requirements covered:
- Dynamic worker list creation (400 workers)
- for loop to generate payment slips
- conditional statements for employee levels
- exception handling
"""

import random


def assign_employee_level(salary, gender):
    """
    Assign employee level based on salary and gender.
    """
    level = "Unassigned"

    if salary > 10000 and salary < 20000:
        level = "A1"

    if salary > 7500 and salary < 30000 and gender.lower() == "female":
        level = "A5-F"

    return level


def generate_workers(num_workers=400):
    """
    Dynamically generate a list of workers.
    Each worker is represented as a dictionary.
    """
    workers = []

    for i in range(1, num_workers + 1):
        worker = {
            "worker_id": i,
            "name": f"Worker_{i}",
            "gender": random.choice(["Male", "Female"]),
            "salary": random.randint(5000, 35000)
        }
        workers.append(worker)

    return workers


def create_payment_slips(workers):
    """
    Generate payment slips for all workers.
    """
    slips = []

    for worker in workers:
        try:
            name = worker["name"]
            gender = worker["gender"]
            salary = worker["salary"]

            if not isinstance(salary, (int, float)):
                raise ValueError(f"Invalid salary for {name}")

            if salary < 0:
                raise ValueError(f"Salary cannot be negative for {name}")

            employee_level = assign_employee_level(salary, gender)

            slip = (
                f"Payment Slip\n"
                f"-------------------------\n"
                f"Worker ID      : {worker['worker_id']}\n"
                f"Worker Name    : {name}\n"
                f"Gender         : {gender}\n"
                f"Weekly Salary  : ${salary:,.2f}\n"
                f"Employee Level : {employee_level}\n"
                f"-------------------------\n"
            )

            slips.append(slip)

        except KeyError as e:
            error_message = f"Missing data field: {e} in worker record {worker}"
            print(error_message)

        except ValueError as e:
            error_message = f"Value error: {e}"
            print(error_message)

        except Exception as e:
            error_message = f"Unexpected error processing worker {worker}: {e}"
            print(error_message)

    return slips


def save_payment_slips(slips, filename="payment_slips.txt"):
    """
    Save payment slips to a text file.
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for slip in slips:
                file.write(slip + "\n")
        print(f"Payment slips successfully saved to '{filename}'")
    except Exception as e:
        print(f"Error saving payment slips: {e}")


def main():
    """
    Main function to run the payroll system.
    """
    try:
        workers = generate_workers(400)
        slips = create_payment_slips(workers)
        save_payment_slips(slips)

        print(f"Total workers processed: {len(workers)}")
        print(f"Total payment slips generated: {len(slips)}")

    except Exception as e:
        print(f"An error occurred in the payroll system: {e}")


if __name__ == "__main__":
    main()