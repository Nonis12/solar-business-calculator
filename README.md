# Solar Business Calculator

A simple Python program that helps estimate whether installing a solar photovoltaic (PV) system makes financial sense.

Built as a project for the Fundamentals of Programming course.

## What it does

The user enters the details of a solar project, and the program calculates:

- Total investment
- Annual savings
- Annual net benefit (savings minus maintenance)
- Payback period
- Return on investment (ROI) over the system's lifetime
- A verdict: profitable or not

## Inputs

- System size (kW)
- Equipment cost (EUR)
- Installation cost (EUR)
- Estimated annual production (kWh)
- Electricity price (EUR per kWh)
- Annual maintenance cost (EUR)
- System lifetime (years)

## How to run

1. Install Python 3.
2. Download `main.py`.
3. Run it in a terminal:

```
python main.py
```

## Example

Input: 5 kW, 4000 equipment, 1500 installation, 5000 kWh, 0.15 per kWh, 100 maintenance, 25 years.

```
--- Results ---
Total investment:       5,500.00 EUR
Cost per kW installed:  1,100.00 EUR/kW
Annual savings:         750.00 EUR
Annual net benefit:     650.00 EUR
Payback period:         8.5 years
ROI over 25 years:     195.5 %

Verdict: PROFITABLE - you earn back the investment in 8.5 years.
```

## Concepts used

Variables, user input, data validation, conditions, loops, functions, and f-string formatting.

## Planned improvements

- Panel degradation and electricity price growth over the years
- Saving results to a file
- Comparing two scenarios
