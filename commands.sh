#!/bin/bash

# Counts the total number of log files in the current directory and its subdirectories.
find . -type f -name "*.log" | wc -l

# Finds all helath log entries with HTTP error status codes (500–599).
find . -type f -name "*.log" -exec cat {} + | grep "health" | cut -d "|" -f 4 | grep -Ec '^[[:space:]]*5[0-9]{2}[[:space:]]*$' | wc -l

# Displays the three most frequent IP addresses in the log files.
find . -type f -name "*.log" -exec cat {} + | cut -d "|" -f 2 | sort | uniq -c | sort -nr | head -n 3

# Identifies the busiest hour based on the number of log entries.
find . -type f -name "*.log" -exec cat {} + | cut -d "|" -f 1 | cut -d " " -f 2 | cut -d ":" -f 1 | sort | uniq -c | sort -nr | head -n 1 

# Finds all log entries containing ERR and displays their filenames and line numbers.
find . -type f -name "*.log" -exec grep -nH 'ERR' {} + | wc -l
