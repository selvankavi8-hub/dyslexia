def simplify_text(text):
    """
    Simulates AI-based text simplification.
    In a real-world scenario, this would consist of an NLP model (e.g., BART, T5).
    For this academic project, we use rule-based replacements and sentence shortening.
    """
    if not text:
        return ""

    # Dictionary of complex words and their simpler synonyms
    simplifications = {
        "utilize": "use",
        "demonstrate": "show",
        "accomplish": "do",
        "maintain": "keep",
        "subsequently": "later",
        "nevertheless": "however",
        "approximately": "about",
        "sufficient": "enough",
        "assistance": "help",
        "commence": "start",
        "terminate": "end",
        "implement": "make",
        "facilitate": "help",
        "component": "part",
        "fundamental": "basic",
        "consequently": "so",
        "regarding": "about",
        "obtain": "get",
        "attempt": "try",
        "provide": "give"
    }

    simplified_text = text

    # Replace complex words
    for word, simple_word in simplifications.items():
        # Case-insensitive replacement (simple approach)
        simplified_text = simplified_text.replace(word, simple_word)
        simplified_text = simplified_text.replace(word.capitalize(), simple_word.capitalize())

    return simplified_text
