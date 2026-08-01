import csv
import sys


def main():

    # Check for correct command-line usage
    if len(sys.argv) != 3:
        print("Usage: python dna.py <CSV file> <DNA.txt file>")
        return 1

    # Read database file into memory as a list of dictionaries
    with open(sys.argv[1]) as file1:
        reader = csv.DictReader(file1)
        database = list(reader)
        # Store fieldnames directly to avoid accessing closed reader references
        str_names = reader.fieldnames[1:]

   # Read DNA sequence file into a variable
    with open(sys.argv[2]) as file2:
        sequence = file2.read()

    # Find longest match of each Short Tandem Repeat (STR) in DNA sequence
    subseq = [0] * len(str_names)
    for i in range(len(str_names)):
        subseq[i] = longest_match(sequence, str_names[i])

    # Check database for matching profiles
    for individual in database:
        match = True
        for j in range(len(str_names)):
            str_name = str_names[j]
            subs_val = individual[str_name]
            if int(subs_val) != subseq[j]:
                match = False
                break
        if match:
            print(f"{individual['name']}")
            return

    print("No match")
    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in sequence, return longest run found
    return longest_run


main()
