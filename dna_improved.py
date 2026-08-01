# DNA Sequence Profiler — Pythonic & Optimized Implementation

import csv
import sys


def main():
    # Validate command-line usage strictly
    if len(sys.argv) != 3:
        sys.exit("Usage: python dna.py data.csv sequence.txt")

    # Read database and extract Short Tandem Repeat (STR) header names
    with open(sys.argv[1], mode="r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        str_names = reader.fieldnames[1:]
        database = list(reader)

    # Read target DNA sequence
    with open(sys.argv[2], mode="r", encoding="utf-8") as seq_file:
        sequence = seq_file.read()

    # Compute longest run for every STR using a dictionary comprehension
    dna_profile = {
        str_name: longest_match(sequence, str_name)
        for str_name in str_names
    }

    # Search for an individual matching all STR counts
    for person in database:
        if all(int(person[str_name]) == dna_profile[str_name] for str_name in str_names):
            print(person["name"])
            return

    print("No match")


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    for i in range(sequence_length):
        count = 0
        while True:
            start = i + count * subsequence_length
            end = start + subsequence_length

            if sequence[start:end] == subsequence:
                count += 1
            else:
                break

        longest_run = max(longest_run, count)

    return longest_run


if __name__ == "__main__":
    main()
