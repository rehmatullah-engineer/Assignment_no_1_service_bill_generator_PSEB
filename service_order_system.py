
import re
from datetime import datetime

SERVICES = {
    1: {
        "name": "AC Service",
        "base_price": 1000,
        "hourly_rate": 800
    },
    2: {
        "name": "Carpenter",
        "base_price": 1200,
        "hourly_rate": 800
    },
    3: {
        "name": "Electrician",
        "base_price": 1500,
        "hourly_rate": 900
    }
}


def get_customer_details():

    print("\nCUSTOMER INFORMATION")
    print("-" * 45)

    name = input("Enter Customer Name: ").strip().title()

    while not name:
        print("Name cannot be empty!")
        name = input("Enter Customer Name: ").strip().title()

    area = input("Enter Area / Address: ").strip().title()

    while not area:
        print("Area cannot be empty!")
        area = input("Enter Area / Address: ").strip().title()

    while True:
        phone = input("Enter Phone Number: ")

        # Remove spaces and dashes
        phone = re.sub(r"[\s-]", "", phone)

        if phone.isdigit() and len(phone) == 11:
            break

        print("Invalid phone number!")
        print("Please enter exactly 11 digits.")

    return name, area, phone


def display_services():

    print("\nAVAILABLE SERVICES")
    print("=" * 55)

    print(f"{'No.':<6}{'Service':<18}{'Base Fee':<15}{'Hourly Rate'}")
    print("-" * 55)

    for number, service in SERVICES.items():

        print(
            f"{number:<6}"
            f"{service['name']:<18}"
            f"Rs. {service['base_price']:<10,}"
            f"Rs. {service['hourly_rate']:,}"
        )

    print("=" * 55)


def select_service():

    while True:

        display_services()

        try:
            choice = int(input("\nSelect Service (1-3): "))

            if choice in SERVICES:
                return SERVICES[choice]

            print("Please select a valid service (1, 2 or 3).")

        except ValueError:
            print("Invalid input! Enter a number.")


def get_hours():

    while True:

        try:
            hours = int(input("\nEnter Service Hours: "))

            if hours >= 1:
                return hours

            print("Hours must be at least 1.")

        except ValueError:
            print("Please enter a valid whole number.")


def calculate_bill(service, hours):

    base_fee = service["base_price"]

    additional_hours = max(0, hours - 1)

    extra_charges = additional_hours * service["hourly_rate"]

    total_bill = base_fee + extra_charges

    return base_fee, additional_hours, extra_charges, total_bill


def generate_invoice(name, area, phone, service, hours):

    base_fee, extra_hours, extra_charges, total = calculate_bill(
        service, hours
    )

    print("\n\n")
    print("=" * 55)
    print("              SERVICE ORDER INVOICE")
    print("=" * 55)

    print(f"Date          : {datetime.now().strftime('%d-%m-%Y %I:%M %p')}")
    print(f"Customer Name : {name}")
    print(f"Service Area  : {area}")
    print(f"Phone Number  : {phone}")

    print("-" * 55)

    print(f"Service       : {service['name']}")
    print(f"Total Hours   : {hours}")
    print(f"Base Fee      : Rs. {base_fee:,}")
    print(f"Extra Hours   : {extra_hours}")
    print(f"Hourly Rate   : Rs. {service['hourly_rate']:,}")
    print(f"Extra Charges : Rs. {extra_charges:,}")

    print("-" * 55)

    print(f"TOTAL BILL    : Rs. {total:,}")

    print("=" * 55)

    print("\nThank you for placing your order!")
    print(f"Our representative will arrive at {area}.")
    print(f"For assistance, contact: {phone}")

    print("\n          THANK YOU FOR CHOOSING US!")
    print("=" * 55)


def main():

    print("\n")
    print("*" * 55)
    print("             SERVICE ORDER SYSTEM")
    print("*" * 55)

    name, area, phone = get_customer_details()

    service = select_service()


    hours = get_hours()


    generate_invoice(name, area, phone, service, hours)




if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n\nOrder cancelled by user.")

    except Exception as error:
        print(f"\nUnexpected error: {error}")
