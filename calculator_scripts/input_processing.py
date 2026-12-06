"""helper for validating and preparing user input"""

def remove_whitespace(text: str) -> str:
    text = "".join(text.split())
    if not text:
        raise ValueError("ERROR: Input text is empty")
    return text

class InputParser:
    def __init__(self, legal_chars: dict):
        self.legal_chars = legal_chars

    # Removes whitespace and checks for illegal characters
    def clean(self, equation: str) -> str:
        cleaned_equation = remove_whitespace(equation)
        for char in cleaned_equation:
            if char not in self.legal_chars:
                raise ValueError(f"Illegal character: {char}")
        return cleaned_equation

    def tokenize(self, equation: str) -> list:
        tokens = []
        number = ""

        for char in equation:
            if char.isdigit() or char == '.':
                number += char
            else:
                if number:
                    tokens.append(float(number))
                    number = ""
                tokens.append(char)

        if number:
            tokens.append(float(number))

        return tokens

    def validate(self, tokens: list) -> None:
        pass