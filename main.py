"""Solar Business Calculator - version 2

Estimates whether a solar PV installation makes financial sense.
Includes panel degradation, electricity price growth, and saving
results to a text file.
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


def get_positive_integer(prompt):
    """Keep asking until the user enters a whole number greater than 0."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a whole number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


# ---------- Calculation functions ----------

def total_investment(equipment_cost, installation_cost):
    return equipment_cost + installation_cost


def annual_savings(production_kwh, price_per_kwh):
    return production_kwh * price_per_kwh


def annual_net_benefit(savings, maintenance):
    return savings - maintenance


def yearly_projection(investment, production, price, maintenance,
                      lifetime, degradation_pct, price_growth_pct):
    """Return a list of (year, net_benefit, cumulative) for each year.

    Production falls by degradation_pct every year and the electricity
    price rises by price_growth_pct every year.
    """
    rows = []
    cumulative = -investment
    for year in range(1, lifetime + 1):
        current_production = production * (1 - degradation_pct / 100) ** (year - 1)
        current_price = price * (1 + price_growth_pct / 100) ** (year - 1)
        net = current_production * current_price - maintenance
        cumulative += net
        rows.append((year, net, cumulative))
    return rows


def payback_from_projection(rows):
    """Years needed to earn back the investment (None if never)."""
    for year, net, cumulative in rows:
        if cumulative >= 0:
            previous = cumulative - net          # balance at start of the year
            fraction = -previous / net           # part of the year needed
            return (year - 1) + fraction
    return None


def roi_percent(investment, final_cumulative):
    """Total return over the system's lifetime, in percent."""
    return final_cumulative / investment * 100


# ---------- File saving ----------

def save_results(lines, filename="solar_results.txt"):
    """Add the results to a text file (each scenario is appended)."""
    with open(filename, "a", encoding="utf-8") as file:
        file.write("\n".join(lines))
        file.write("\n" + "-" * 40 + "\n\n")


# ---------- Program flow ----------

def run_scenario():
    print("\n--- Enter your solar project data ---")
    system_size = get_positive_number("System size (kW): ")
    equipment = get_positive_number("Equipment cost (EUR): ")
    installation = get_positive_number("Installation cost (EUR): ")
    production = get_positive_number("Estimated annual production (kWh): ")
    price = get_positive_number("Electricity price (EUR per kWh): ")
    maintenance = get_non_negative_number("Annual maintenance cost (EUR): ")
    lifetime = get_positive_integer("System lifetime (whole years, e.g. 25): ")
    degradation = get_non_negative_number(
        "Yearly panel degradation (%, e.g. 0.5, or 0 for none): ")
    price_growth = get_non_negative_number(
        "Yearly electricity price growth (%, e.g. 2, or 0 for none): ")

    investment = total_investment(equipment, installation)
    savings = annual_savings(production, price)
    first_year_benefit = annual_net_benefit(savings, maintenance)

    rows = yearly_projection(investment, production, price, maintenance,
                             lifetime, degradation, price_growth)
    payback = payback_from_projection(rows)
    final_cumulative = rows[-1][2]
    roi = roi_percent(investment, final_cumulative)

    # Build the results as a list of lines (used for printing AND saving)
    lines = [
        "--- Results ---",
        f"System size:            {system_size:,.1f} kW",
        f"Total investment:       {investment:,.2f} EUR",
        f"Cost per kW installed:  {investment / system_size:,.2f} EUR/kW",
        f"Year-1 savings:         {savings:,.2f} EUR",
        f"Year-1 net benefit:     {first_year_benefit:,.2f} EUR",
        f"Degradation / price growth: {degradation}% / {price_growth}% per year",
    ]

    if payback is None:
        lines.append("Payback period:         never within the system lifetime")
    else:
        lines.append(f"Payback period:         {payback:.1f} years")
    lines.append(f"Net profit over {lifetime} years: {final_cumulative:,.2f} EUR")
    lines.append(f"ROI over {lifetime} years:     {roi:.1f} %")

    # Verdict (conditions)
    if payback is None:
        lines.append("\nVerdict: NOT profitable with these numbers.")
    else:
        lines.append(f"\nVerdict: PROFITABLE - you earn back the investment "
                     f"in {payback:.1f} years.")

    print()
    for line in lines:
        print(line)

    # Optional: year-by-year table
    show_table = input("\nShow year-by-year table? (y/n): ").strip().lower()
    if show_table == "y":
        print(f"\n{'Year':<6}{'Net benefit':>14}{'Cumulative':>16}")
        for year, net, cumulative in rows:
            print(f"{year:<6}{net:>14,.2f}{cumulative:>16,.2f}")

    # Optional: save to file
    save = input("\nSave these results to a file? (y/n): ").strip().lower()
    if save == "y":
        save_results(lines)
        print("Results saved to solar_results.txt")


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
