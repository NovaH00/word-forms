from collections import defaultdict
from rich.console import Console
from rich.table import Table


from lemminflect import getAllLemmas, getAllInflections

# The mapping from tags to readable descriptions remains the same.
TAG_MAP = {
    'NN': ('Noun', 'Singular'),
    'NNS': ('Noun', 'Plural'),
    'VB': ('Verb', 'Base Form'),
    'VBP': ('Verb', 'Present Tense'),
    'VBZ': ('Verb', 'Present Tense (3rd Person)'),
    'VBG': ('Verb', 'Present Participle (-ing)'),
    'VBD': ('Verb', 'Past Tense'),
    'VBN': ('Verb', 'Past Participle'),
    'JJ': ('Adjective', 'Base Form'),
    'JJR': ('Adjective', 'Comparative'),
    'JJS': ('Adjective', 'Superlative'),
}

def get_word_forms_detailed(word: str) -> dict:
    """
    Finds all forms of a word and categorizes them by their specific grammatical role.
    This function remains unchanged.
    """
    lemmas = set(sum(getAllLemmas(word.lower()).values(), ()))

    if not lemmas:
        return {"error": f"Could not find a base form for '{word}'."}

    results = defaultdict(lambda: defaultdict(set))

    for lemma in lemmas:
        inflections = getAllInflections(lemma)
        has_verb_inflections = any(tag.startswith('V') for tag in inflections)
        has_noun_inflections = any(tag.startswith('N') for tag in inflections)

        if has_verb_inflections:
            results['Verb']['Base Form'].add(lemma)
        if has_noun_inflections:
            results['Noun']['Singular'].add(lemma)

        for tag, forms_tuple in inflections.items():
            if tag in TAG_MAP:
                major_pos, form_description = TAG_MAP[tag]
                results[major_pos][form_description].update(forms_tuple)

    return results

def print_forms_table_rich(word_data: dict, input_word: str):
    """
    Prints the collected word form data using 'rich', highlighting the original input word.
    """
    if "error" in word_data:
        print(word_data["error"])
        return

    console = Console()
    table = Table(
        title=f"\n[bold magenta]Forms for '{input_word}'[/bold magenta]",
        show_header=True,
        header_style="bold cyan"
    )
    table.add_column("Part of Speech", style="dim", width=15)
    table.add_column("Form Description", style="dim")
    table.add_column("Word(s)", style="bold")

    sorted_pos = sorted(word_data.keys())
    input_word_lower = input_word.lower() # Use lowercase for matching

    for i, major_pos in enumerate(sorted_pos):
        forms = word_data[major_pos]
        for form_desc, words in sorted(forms.items()):
            
            # --- HIGHLIGHTING LOGIC ---
            # Create a list of words, highlighting the input word if it's present.
            processed_words = []
            for word in sorted(list(words)):
                if word.lower() == input_word_lower:
                    # Apply markup to the matching word
                    processed_words.append(f"[bold yellow on black]{word}[/bold yellow on black]")
                else:
                    processed_words.append(word)
            words_str = ", ".join(processed_words)
            # --- END HIGHLIGHTING LOGIC ---

            table.add_row(major_pos, form_desc, words_str)

        if i < len(sorted_pos) - 1:
            table.add_section()

    console.print(table)