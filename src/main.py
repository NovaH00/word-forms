import argparse
import sys
import os

from lemma import get_word_forms_detailed, print_forms_table_rich

def main():
    """
    Parses command-line arguments and displays the word forms table.
    """
    # --- DYNAMIC HELP MESSAGE LOGIC ---
    # Get the base name of the program that was executed.
    # os.path.basename strips any path info, so 'path/to/wordforms.exe' becomes 'wordforms.exe'.
    # sys.argv[0] is the name of the script/executable being run.
    prog_name = os.path.basename(sys.argv[0])

    # Determine how the program should be invoked in the examples.
    # If it's a Python script, we should show 'python script.py'.
    # If it's an executable, we should just show its name.
    if prog_name.endswith('.py'):
        # We are running as a script
        invocation_name = f"python {prog_name}"
    else:
        # We are running as a compiled executable
        invocation_name = prog_name

    # Create the dynamic help text that will be shown at the end.
    epilog_text = (f"Example Usage:\n"
                   f"  {invocation_name} went\n"
                   f"  {invocation_name} phenomena\n"
                   f"  {invocation_name} walks")
    # --- END DYNAMIC LOGIC ---


    # 1. Set up the argument parser
    parser = argparse.ArgumentParser(
        description="A command-line tool to find all grammatical forms of an English word.",
        # Use our dynamic epilog text here
        epilog=epilog_text,
        formatter_class=argparse.RawTextHelpFormatter,
        # Explicitly set the program name in the usage message (e.g., "usage: wordforms [-h] word")
        prog=prog_name
    )

    # 2. Add the required positional argument
    parser.add_argument(
        "word",
        type=str,
        help="The English word you want to analyze."
    )

    # 3. Parse the arguments provided by the user
    args = parser.parse_args()

    # 4. Get the data and print the table
    word_to_check = args.word
    
    word_data = get_word_forms_detailed(word_to_check)
    print_forms_table_rich(word_data, word_to_check)


if __name__ == "__main__":
    main()