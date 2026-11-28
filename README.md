# DNA Sequence Analyzer

A console-based Python application for storing, validating, analyzing, searching, and saving DNA sequences (`A`, `C`, `G`, `T`).

## Team Members & Responsibilities
- **Leo El Assad:** Sequence storage, ID/base validation (`SequenceValidator`), sequence addition/deletion (`SequenceCollection`), and project setup (Issue #1).
- **Antoine:** Sequence length, base composition counts (`A`, `C`, `G`, `T`), GC% calculation, and summary table formatting (Issue #2).
- **Hady:** Overlapping DNA motif search (`find_pattern`) and reverse complement generation (`reverse_complement`) (Issues #3 & #4).
- **Clovis:** File persistence (`FileManager.save` and `FileManager.load` using `sequences.txt`) and error-safe file loading (Issue #5).
- **All Members:** Edge-case testing and verification (Issue #6).

## How to Run
1. Download or clone the repository and ensure Python 3 is installed.
2. Open `dna_analyzer.py` in Spyder (or run `python dna_analyzer.py` in a terminal).
3. On startup, five sample sequences (`S1`–`S5`) are loaded automatically.
4. Enter a number from `1` to `9` to use the interactive menu:
   - `1` – Add a new validated DNA sequence
   - `2` – Analyze a sequence (length, base counts, GC%)
   - `3` – Find all 0-based positions of an overlapping DNA pattern
   - `4` – Generate the reverse complement of a sequence
   - `5` – List all stored sequences in a formatted summary table
   - `6` – Delete a sequence by ID
   - `7` – Save all sequences to `sequences.txt`
   - `8` – Load sequences from `sequences.txt`
   - `9` – Exit the program

## How to Test
- **Validation:** Try adding `S6` with lowercase `atgc` (converts to `ATGC`), then try adding duplicate ID `S1` or invalid bases `ATX1` to verify error handling.
- **Analysis:** Analyze `S5` (`ATGC`) to verify length `4`, equal base counts (`1` each), and `50.00%` GC.
- **Pattern Search & Reverse Complement:** Search `AA` in `S3` (`AAAA`) to verify overlapping indices `0, 1, 2`, and run reverse complement on `S5` (`ATGC`) to get `GCAT`.
- **Save & Load:** Save records with option `7`, delete a record with option `6`, and restore it with option `8`.
