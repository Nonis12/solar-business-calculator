# Solar Business Calculator

A simple Python program that helps estimate whether installing a solar photovoltaic (PV) system makes financial sense.

Built as a project for the Fundamentals of Programming course.

## What it does

The user enters the details of a solar project, and the program calculates:

- Total investment
- Cost per kW installed
- Year-1 savings and net benefit (savings minus maintenance)
- Payback period
- Net profit and return on investment (ROI) over the system's lifetime
- A verdict: profitable or not

It also:

- Models yearly panel degradation and electricity price growth
- Optionally shows a year-by-year table (net benefit and cumulative balance)
- Optionally saves the results to a text file (`solar_results.txt`)
- Lets the user test several scenarios in a row

## Inputs

- System size (kW)
- Equipment cost (EUR)
- Installation cost (EUR)
- Estimated annual production (kWh)
- Electricity price (EUR per kWh)
- Annual maintenance cost (EUR)
- System lifetime (whole years)
- Yearly panel degradation (%)
- Yearly electricity price growth (%)

All inputs are validated: the program keeps asking until it gets a valid number.

## How to run

1. Install Python 3.
2. Download `main.py`.
3. Run it in a terminal:

```
python main.py
```

4. Enter the project data when asked.
5. After the results, choose `y` to see the year-by-year table and/or to save the results to `solar_results.txt` in the same folder.

## Example

Input: 5 kW, 4000 equipment, 1500 installation, 5000 kWh, 0.15 EUR per kWh, 100 maintenance, 25 years, 0.5% degradation, 2% price growth.

```
--- Results ---
System size:            5.0 kW
Total investment:       5,500.00 EUR
Cost per kW installed:  1,100.00 EUR/kW
Year-1 savings:         750.00 EUR
Year-1 net benefit:     650.00 EUR
Degradation / price growth: 0.5% / 2.0% per year
Payback period:         8.0 years
Net profit over 25 years: 14,518.92 EUR
ROI over 25 years:     264.0 %

Verdict: PROFITABLE - you earn back the investment in 8.0 years.
```

With 0% degradation and 0% price growth, the same project gives a payback of 8.5 years and an ROI of 195.5%.

## Concepts used

Variables, user input, data validation (`try/except`), conditions, loops (year-by-year projection), functions, f-string formatting, and file handling.

## Simplifications

This is a learning project. It uses a constant yearly degradation and price growth, and ignores taxes, subsidies, financing costs, and inverter replacement.

## Planned improvements

- Comparing two scenarios side by side
