"""Solar Business Calculator - version 1 (core features).

Estimates whether a solar PV installation makes financial sense.
"""


# ---------- Input helpers (with data validation) ----------

def get_positive_number(prompt):
    """Keep asking until the user enters a number greater than 0."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_non_negative_number(prompt):
    """Same as above, but 0 is allowed (e.g. no maintenance cost)."""
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Please enter 0 or a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")


# ---------- Calculation functions ----------

def total_investment(equipment_cost, installation_cost):
    return equipment_cost + installation_cost


def annual_savings(production_kwh, price_per_kwh):
    return production_kwh * price_per_kwh


def annual_net_benefit(savings, maintenance):
    return savings - maintenance


def payback_period(investment, net_benefit):
    """Years needed to earn back the investment (None if never)."""
    if net_benefit <= 0:
        return None
    return investment / net_benefit


def roi_percent(investment, net_benefit, lifetime_years):
    """Total return over the system's lifetime, in percent."""
    total_gain = net_benefit * lifetime_years - investment
    return total_gain / investment * 100


# ---------- Program flow ----------

def run_scenario():
    print("\n--- Enter your solar project data ---")
    system_size = get_positive_number("System size (kW): ")
    equipment = get_positive_number("Equipment cost (EUR): ")
    installation = get_positive_number("Installation cost (EUR): ")
    production = get_positive_number("Estimated annual production (kWh): ")
    price = get_positive_number("Electricity price (EUR per kWh): ")
    maintenance = get_non_negative_number("Annual maintenance cost (EUR): ")
    lifetime = get_positive_number("System lifetime (years, e.g. 25): ")

    investment = total_investment(equipment, installation)
    savings = annual_savings(production, price)
    net_benefit = annual_net_benefit(savings, maintenance)
    payback = payback_period(investment, net_benefit)
    roi = roi_percent(investment, net_benefit, lifetime)

    print("\n--- Results ---")
    print(f"Total investment:       {investment:,.2f} EUR")
    print(f"Cost per kW installed:  {investment / system_size:,.2f} EUR/kW")
    print(f"Annual savings:         {savings:,.2f} EUR")
    print(f"Annual net benefit:     {net_benefit:,.2f} EUR")

    if payback is None:
        print("Payback period:         never (annual benefit is not positive)")
    else:
        print(f"Payback period:         {payback:.1f} years")
    print(f"ROI over {lifetime:.0f} years:     {roi:.1f} %")

    # Verdict (conditions)
    if payback is None or payback > lifetime:
        print("\nVerdict: NOT profitable with these numbers.")
    else:
        print(f"\nVerdict: PROFITABLE - you earn back the investment in "
              f"{payback:.1f} years.")


def main():
    print("=== Solar Business Calculator ===")
    while True:
        run_scenario()
        again = input("\nTry another scenario? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()