"""helper for validating and preparing user input"""

def remove_whitespace(text: str) -> str:
    text = "".join(text.split())
    if not text:
        raise ValueError("ERROR: Input text is empty")
    return text

class InputValidator:
    def __init__(self, legal_chars: dict):
        self.legal_chars = legal_chars

    def clean(self, equation: str) -> str:
        cleaned_equation = remove_whitespace(equation)
        for char in cleaned_equation:
            if char not in self.legal_chars:
                raise ValueError(f"Illegal character: {char}")
        return cleaned_equation
