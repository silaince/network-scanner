# Network Scanner

A Python-based network scanning project that validates IPv4 addresses, calculates network information, checks local connectivity, and saves results to a CSV file.

## Features

- IPv4 address validation
- Subnet mask validation
- Network address calculation
- Broadcast address calculation
- Total IP address calculation
- Localhost connectivity test using Ping
- Connection timeout handling
- CSV report generation with date and time

## Technologies

- Python 3
- ipaddress
- subprocess
- csv
- os
- datetime

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run the following command:

```bash
python main.py
```

4. Enter an IPv4 address and subnet mask when prompted.

## Output

The program displays network information and performs a connectivity test against the local computer (`127.0.0.1`).

Results are saved in `network_scan_results.csv`.

## Purpose

This project was developed to practice Python programming, IP addressing, subnetting, and basic network connectivity concepts.