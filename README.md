# DNA Profiling & STR Sequence Matcher

## Description
This project implements a DNA profiling application written in Python as part of Harvard University's CS50x curriculum. The tool analyzes a raw DNA sequence string to identify individuals by matching Short Tandem Repeat (STR) counts against a database of known personal DNA profiles.

Short Tandem Repeats (STRs) are short sequences of DNA bases (e.g., `AGAT` or `AATG`) that repeat consecutively at specific location markers across the human genome. By identifying the longest consecutive run of multiple STRs, the program creates an analytical genetic profile capable of uniquely identifying individuals or reporting a "No match" result.

## Key Technical Features
* **File I/O Handling:** Reads and parses CSV database files using Python's `csv.DictReader` and reads raw text sequence files.
* **Algorithmic STR Pattern Analysis:** Calculates the longest continuous repeat chain for arbitrary target STR sub-sequences within massive string buffers.
* **Dictionary Profile Mapping:** Maps database field headers dynamically to generated STR counts without hardcoding specific gene markers.
* **Short-Circuit Verification:** Evaluates individual profile matches efficiently using Python generator expressions and conditional logic.

## How It Works
1. **Database Parsing:** The CSV database is loaded into memory, extracting individual names alongside expected STR consecutive repetition thresholds.
2. **STR Counting:** For each STR listed in the CSV header, the algorithm scans the sequence text file to compute the maximum consecutive occurrences.
3. **Forensic Matching:** The program iterates through every candidate profile in the database. If all evaluated STR counts match the sequence analysis exactly, the program outputs the matched person's name.

## File Structure
* `dna.py`: Core Python script containing the command-line interface and matching logic.
* `databases/`: Directory containing target CSV database files (e.g., `small.csv`, `large.csv`).
* `sequences/`: Directory containing sample `.txt` DNA sequence files.

## Usage & Execution

Execute the script via the command line, providing a CSV database file and a target DNA sequence text file as arguments:

```bash
python dna.py databases/large.csv sequences/5.txt

$ python dna.py databases/large.csv sequences/5.txt
Lavender

$ python dna.py databases/small.csv sequences/1.txt
Bob

$ python dna.py databases/small.csv sequences/4.txt
No match
