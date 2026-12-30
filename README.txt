# File Integrity Monitor

A Python script that detects added, deleted and modified files
using SHA-256 hashes.

## Features
- Creates a baseline of the files in the watched folder
- Reports added, deleted and modified files, including in subfolders
- Records detected changes with timestamps in changes.log

## Requirements
Python 3 (no external libraries)

## How to run
1. Create a folder named watched and add some files.
2. Run python monitor.py to create the baseline.
3. Change the files and run python monitor.py again.

To reset the baseline, delete baseline.json and rerun.

## Limitations
- Checks for changes only when run, not in real time
- Timestamps show when a change was detected, not when it happened
- Unresolved changes are logged again on each run
- baseline.json and changes.log are not protected from tampering
- A renamed file appears as one deleted and one added