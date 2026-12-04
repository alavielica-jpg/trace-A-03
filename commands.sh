#!/bin/bash

# Counts the total number of log files in the current directory and its subdirectories.
find . -type f -name "*.log" | wc -l

# Finds all helath log entries with HTTP error status codes (500–599).
find . -type f -name "*.log" -exec awk -F '|' '
{
    if ($0 ~ /^[[:space:]]*$/) next
    if (NF != 5) next

    for (i=1; i<=5; i++) {
        gsub(/^[[:space:]]+|[[:space:]]+$/, "", $i)
        if ($i == "") next_record = 1
    }

    if (next_record) {
        next_record = 0
        next
    }

    time = $1
    sub(/^.*[[:space:]]/, "", time)
    n = split(time, t, ":")

    if (n != 3 || t[1] !~ /^[0-9][0-9]?$/ ||
        t[2] !~ /^[0-9][0-9]$/ ||
        t[3] !~ /^[0-9][0-9]$/ ||
        t[1] > 23 || t[2] > 59 || t[3] > 59) next

    status = $4
    gsub(/۰/,"0",status)
    gsub(/۱/,"1",status)
    gsub(/۲/,"2",status)
    gsub(/۳/,"3",status)
    gsub(/۴/,"4",status)
    gsub(/۵/,"5",status)
    gsub(/۶/,"6",status)
    gsub(/۷/,"7",status)
    gsub(/۸/,"8",status)
    gsub(/۹/,"9",status)

    if (status ~ /^[0-9][0-9][0-9]$/ &&
        status >= 500 && status <= 599)
        count++
}
END {
    print count+0
}
' {} +
# Displays the three most frequent IP addresses in the log files.
find . -type f -name "*.log" -exec cat {} + | cut -d "|" -f 2 | sort | uniq -c | sort -nr | head -n 3

# Identifies the busiest hour based on the number of log entries.
find . -type f -name "*.log" -exec cat {} + | cut -d "|" -f 1 | cut -d " " -f 2 | cut -d ":" -f 1 | sort | uniq -c | sort -nr | head -n 1 

# Finds all broken requests
find . -type f -name "*.log" -exec awk -F '|' '
function trim(s) {
    gsub(/^[[:space:]]+|[[:space:]]+$/, "", s)
    return s
}
{
    if ($0 ~ /^[[:space:]]*$/) next

    broken = 0

    if (NF != 5) {
        broken = 1
    } else {
        for (i=1; i<=5; i++) {
            field[i] = trim($i)
            if (field[i] == "") broken = 1
        }

        status = field[4]
        gsub(/۰/,"0",status)
        gsub(/۱/,"1",status)
        gsub(/۲/,"2",status)
        gsub(/۳/,"3",status)
        gsub(/۴/,"4",status)
        gsub(/۵/,"5",status)
        gsub(/۶/,"6",status)
        gsub(/۷/,"7",status)
        gsub(/۸/,"8",status)
        gsub(/۹/,"9",status)

        if (status !~ /^[0-9][0-9][0-9]$/)
            broken = 1

        n = split(field[1], timestamp, /[[:space:]]+/)
        n = split(timestamp[n], t, ":")

        if (n != 3 ||
            length(t[1]) < 1 || length(t[1]) > 2 ||
            t[1] !~ /^[0-9]+$/ ||
            t[2] !~ /^[0-9][0-9]$/ ||
            t[3] !~ /^[0-9][0-9]$/ ||
            t[1] > 23 || t[2] > 59 || t[3] > 59)
            broken = 1
    }

    if (broken)
        print FILENAME ":" FNR ": " $0
}' {} + | wc -l
