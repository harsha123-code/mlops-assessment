MLOps Assessment Solution

This project processes market data from a CSV file, computes a rolling mean on the close price, generates trading signals, and exports performance metrics in JSON format.

Features

Reads configuration from YAML file
Loads and processes CSV market data
Calculates rolling mean using configurable window size
Generates trading signals
Creates metrics output in JSON format
Logs execution details in a log file


Project Structure

run.py
config.yaml
data.csv 
metrics.json 
run.log 
requirements.txt


Output Metrics

The script generates a metrics.json file containing:

version
rows_processed
signal_rate
latency_ms
seed
status

Logging

Execution details are stored in run.log.

Technologies Used
Python
Pandas
NumPy
PyYAML
JSON
Logging
