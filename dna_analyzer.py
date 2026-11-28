import os

DEFAULT_FILE = "sequences.txt"


class DNASequence:
    def __init__(self, seq_id, bases):
        self.seq_id = seq_id
        self.bases = bases


class SequenceCollection:
    def __init__(self):
        self.sequences = {}

    def has_sequence(self, seq_id):
        return seq_id in self.sequences


def create_sample_collection():
    collection = SequenceCollection()
    collection.sequences["S1"] = DNASequence("S1", "ATGCGTACGTTAGC")
    collection.sequences["S2"] = DNASequence("S2", "GGGCCCGGGCCC")
    collection.sequences["S3"] = DNASequence("S3", "AAAA")
    collection.sequences["S4"] = DNASequence("S4", "ATATATGCGCATAT")
    collection.sequences["S5"] = DNASequence("S5", "ATGC")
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


def main():
    collection = create_sample_collection()
    print("Welcome! " + str(len(collection.sequences)) + " sample sequences are loaded.")

    running = True
    while running:
        show_menu()
        choice = get_menu_choice()

        if choice == "9":
            print("Goodbye!")
            running = False
        else:
            print("Feature not implemented yet.")


if __name__ == "__main__":
    main()
