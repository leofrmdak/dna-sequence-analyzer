import os
 
DEFAULT_FILE = "sequences.txt"
 
 
class SequenceValidator:
    def __init__(self):
        self.allowed_bases = "ACGT"
 
    def clean(self, text):
        return text.strip().upper()
 
    def check_id(self, seq_id, existing_ids):
        if seq_id == "":
            return "The ID cannot be empty."
        if "," in seq_id:
            return "The ID cannot contain a comma."
        if seq_id in existing_ids:
            return "The ID '" + seq_id + "' already exists."
        return ""
 
    def check_bases(self, bases):
        if bases == "":
            return "The sequence cannot be empty."
        for letter in bases:
            if letter not in self.allowed_bases:
                return "Invalid letter '" + letter + "'. Only A, C, G and T are allowed."
        return ""
 
 
class DNASequence:
    def __init__(self, seq_id, bases):
        self.seq_id = seq_id
        self.bases = bases
 
    def length(self):
        return len(self.bases)
 
    def count_bases(self):
        counts = {"A": 0, "C": 0, "G": 0, "T": 0}
        for base in self.bases:
            if base in counts:
                counts[base] += 1
        return counts
 
    def gc_percentage(self):
        if len(self.bases) == 0:
            return 0.0
        counts = self.count_bases()
        gc = counts["G"] + counts["C"]
        return (gc / len(self.bases)) * 100
 
    def find_pattern(self, pattern):
        positions = []
        step = len(pattern)
        if step == 0 or step > len(self.bases):
            return positions
        for i in range(len(self.bases) - step + 1):
            if self.bases[i:i + step] == pattern:
                positions.append(i)
        return positions
 
    def reverse_complement(self):
        pairs = {"A": "T", "T": "A", "C": "G", "G": "C"}
        result = ""
        for base in reversed(self.bases):
            result += pairs[base]
        return result
 
 
class SequenceCollection:
    def __init__(self):
        self.sequences = {}
        self.validator = SequenceValidator()
 
    def add_sequence(self, seq_id, text):
        seq_id = seq_id.strip()
        error = self.validator.check_id(seq_id, self.sequences)
        if error != "":
            return False, error
 
        bases = self.validator.clean(text)
        error = self.validator.check_bases(bases)
        if error != "":
            return False, error
 
        self.sequences[seq_id] = DNASequence(seq_id, bases)
        return True, "Sequence '" + seq_id + "' added (" + str(len(bases)) + " bases)."
 
    def has_sequence(self, seq_id):
        return seq_id in self.sequences
 
    def remove_sequence(self, seq_id):
        seq_id = seq_id.strip()
        if seq_id not in self.sequences:
            return False, "No sequence with ID '" + seq_id + "'."
        del self.sequences[seq_id]
        return True, "Sequence '" + seq_id + "' deleted."
 
    def summary_rows(self):
        rows = []
        for seq_id in self.sequences:
            seq = self.sequences[seq_id]
            counts = seq.count_bases()
            rows.append((
                seq.seq_id,
                seq.length(),
                counts["A"],
                counts["C"],
                counts["G"],
                counts["T"],
                seq.gc_percentage()
            ))
        return rows
 
 
class FileManager:
    def __init__(self, filename=DEFAULT_FILE):
        self.filename = filename
 
    def save(self, collection):
        try:
            file = open(self.filename, "w")
            for seq_id in collection.sequences:
                seq = collection.sequences[seq_id]
                file.write(seq.seq_id + "," + seq.bases + "\n")
            file.close()
            return True, "Saved " + str(len(collection.sequences)) + " sequence(s) to '" + self.filename + "'."
        except OSError as e:
            return False, "Could not save file: " + str(e)
 
    def load(self, collection):
        if not os.path.exists(self.filename):
            return False, "File '" + self.filename + "' was not found."
        try:
            file = open(self.filename, "r")
            lines = file.readlines()
            file.close()
        except OSError as e:
            return False, "Could not read file: " + str(e)
 
        new_sequences = {}
        loaded = 0
        skipped = 0
        for line in lines:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            if len(parts) != 2:
                skipped += 1
                continue
            seq_id = parts[0].strip()
            bases = collection.validator.clean(parts[1])
            if seq_id == "" or "," in seq_id or seq_id in new_sequences:
                skipped += 1
                continue
            if collection.validator.check_bases(bases) != "":
                skipped += 1
                continue
            new_sequences[seq_id] = DNASequence(seq_id, bases)
            loaded += 1
 
        if loaded == 0:
            return False, "No valid sequences found in '" + self.filename + "'."
 
        collection.sequences = new_sequences
        msg = "Loaded " + str(loaded) + " sequence(s) from '" + self.filename + "'."
        if skipped > 0:
            msg += " Skipped " + str(skipped) + " invalid line(s)."
        return True, msg
 
 
def create_sample_collection():
    collection = SequenceCollection()
    collection.add_sequence("S1", "ATGCGTACGTTAGC")
    collection.add_sequence("S2", "GGGCCCGGGCCC")
    collection.add_sequence("S3", "AAAA")
    collection.add_sequence("S4", "ATATATGCGCATAT")
    collection.add_sequence("S5", "ATGC")
    return collection
 
 
def show_menu():
    print()
    print("===== DNA SEQUENCE ANALYZER =====")
    print("1. Add a sequence")
    print("2. Analyze a sequence (length, base counts, GC%)")
    print("3. Find a pattern in a sequence")
    print("4. Reverse complement of a sequence")
    print("5. List all sequences")
    print("6. Delete a sequence")
    print("7. Save sequences to file")
    print("8. Load sequences from file")
    print("9. Exit")
 
 
def get_menu_choice():
    while True:
        choice = input("Choose an option (1-9): ").strip()
        if choice in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            return choice
        print("Invalid choice '" + choice + "'. Please enter a number from 1 to 9.")
 
 
def ask_for_sequence(collection):
    if len(collection.sequences) == 0:
        print("There are no sequences stored. Add or load some first.")
        return None
    while True:
        seq_id = input("Sequence ID (press Enter to cancel): ").strip()
        if seq_id == "":
            print("Cancelled.")
            return None
        if collection.has_sequence(seq_id):
            return collection.sequences[seq_id]
        print("No sequence with ID '" + seq_id + "'. Try again.")
 
 
def add_sequence_option(collection):
    while True:
        seq_id = input("New sequence ID (press Enter to cancel): ").strip()
        if seq_id == "":
            print("Cancelled.")
            return
        error = collection.validator.check_id(seq_id, collection.sequences)
        if error == "":
            break
        print(error + " Try again.")
 
    while True:
        text = input("DNA sequence (A, C, G, T only; Enter to cancel): ")
        if text.strip() == "":
            print("Cancelled.")
            return
        bases = collection.validator.clean(text)
        error = collection.validator.check_bases(bases)
        if error == "":
            break
        print(error + " Try again.")
 
    ok, message = collection.add_sequence(seq_id, bases)
    print(message)
 
 
def delete_option(collection):
    seq = ask_for_sequence(collection)
    if seq is None:
        return
    ok, message = collection.remove_sequence(seq.seq_id)
    print(message)
 
 
def analyze_option(collection):
    seq = ask_for_sequence(collection)
    if seq is None:
        return
    counts = seq.count_bases()
    print()
    print("Analysis for " + seq.seq_id + " (" + seq.bases + "):")
    print("Length: " + str(seq.length()))
    print("Counts: A=" + str(counts["A"]) + ", C=" + str(counts["C"]) +
          ", G=" + str(counts["G"]) + ", T=" + str(counts["T"]))
    print("GC%: " + format(seq.gc_percentage(), ".2f") + "%")
 
 
def list_option(collection):
    rows = collection.summary_rows()
    if len(rows) == 0:
        print("No sequences stored.")
        return
    print()
    print(format("ID", "<8") + format("Len", "<6") + format("A", "<5") +
          format("C", "<5") + format("G", "<5") + format("T", "<5") + "GC%")
    print("-" * 42)
    for row in rows:
        print(format(row[0], "<8") + format(str(row[1]), "<6") +
              format(str(row[2]), "<5") + format(str(row[3]), "<5") +
              format(str(row[4]), "<5") + format(str(row[5]), "<5") +
              format(row[6], ".2f") + "%")
 
 
def pattern_option(collection):
    seq = ask_for_sequence(collection)
    if seq is None:
        return
    while True:
        text = input("Pattern to search (A, C, G, T only; Enter to cancel): ")
        if text.strip() == "":
            print("Cancelled.")
            return
        pattern = collection.validator.clean(text)
        error = collection.validator.check_bases(pattern)
        if error == "":
            break
        print(error + " Try again.")
 
    positions = seq.find_pattern(pattern)
    if len(positions) == 0:
        print("Pattern '" + pattern + "' not found in " + seq.seq_id + ".")
    else:
        pos_text = ", ".join(str(p) for p in positions)
        print("Pattern '" + pattern + "' found in " + seq.seq_id +
              " at index(es): " + pos_text)
 
 
def reverse_complement_option(collection):
    seq = ask_for_sequence(collection)
    if seq is None:
        return
    rev_comp = seq.reverse_complement()
    print()
    print("Original (" + seq.seq_id + "): " + seq.bases)
    print("Reverse complement: " + rev_comp)
 
 
def save_option(collection, file_manager):
    ok, message = file_manager.save(collection)
    print(message)
 
 
def load_option(collection, file_manager):
    ok, message = file_manager.load(collection)
    print(message)
 
 
def main():
    collection = create_sample_collection()
    file_manager = FileManager()
    print("Welcome! " + str(len(collection.sequences)) + " sample sequences are loaded.")
 
    running = True
    while running:
        show_menu()
        choice = get_menu_choice()
 
        if choice == "1":
            add_sequence_option(collection)
        elif choice == "2":
            analyze_option(collection)
        elif choice == "3":
            pattern_option(collection)
        elif choice == "4":
            reverse_complement_option(collection)
        elif choice == "5":
            list_option(collection)
        elif choice == "6":
            delete_option(collection)
        elif choice == "7":
            save_option(collection, file_manager)
        elif choice == "8":
            load_option(collection, file_manager)
        elif choice == "9":
            print("Goodbye!")
            running = False
        else:
            print("Feature not implemented yet.")
 
 
if __name__ == "__main__":
    main()