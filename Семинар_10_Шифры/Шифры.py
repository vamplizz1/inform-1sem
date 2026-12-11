class Atbash:
    alphabet = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'

    def encode(self, text):
        return ''.join(self._change(letter) for letter in text)

    def _change(self, letter):
        lower = letter.lower()
        if lower not in self.alphabet:
            return letter
        changed = self.alphabet[-self.alphabet.index(lower) - 1]
        return changed.upper() if letter.isupper() else changed

    decode = encode


class Caesar:
    alphabet = Atbash.alphabet

    def __init__(self, key):
        self.key = key

    def _shift(self, text, key):
        result = []
        for letter in text:
            lower = letter.lower()
            if lower in self.alphabet:
                changed = self.alphabet[(self.alphabet.index(lower) + key) % len(self.alphabet)]
                result.append(changed.upper() if letter.isupper() else changed)
            else:
                result.append(letter)
        return ''.join(result)

    def encode(self, text):
        return self._shift(text, self.key)

    def decode(self, text):
        return self._shift(text, -self.key)


class Monoalphabet:
    alphabet = Atbash.alphabet

    def __init__(self, keytable):
        if len(keytable) != len(self.alphabet) or set(keytable) != set(self.alphabet):
            raise ValueError('Ключ должен быть перестановкой алфавита')
        self.keytable = keytable
        self.encoding = str.maketrans(self.alphabet + self.alphabet.upper(), keytable + keytable.upper())
        self.decoding = str.maketrans(keytable + keytable.upper(), self.alphabet + self.alphabet.upper())

    def encode(self, text):
        return text.translate(self.encoding)

    def decode(self, text):
        return text.translate(self.decoding)


class Vigenere:
    alphabet = Atbash.alphabet

    def __init__(self, keyword):
        if not keyword or any(letter.lower() not in self.alphabet for letter in keyword):
            raise ValueError('Ключ должен состоять из русских букв')
        self.keyword = keyword.lower()

    def _convert(self, text, direction):
        result = []
        for index, letter in enumerate(text):
            lower = letter.lower()
            if lower in self.alphabet:
                shift = self.alphabet.index(self.keyword[index % len(self.keyword)]) * direction
                changed = self.alphabet[(self.alphabet.index(lower) + shift) % len(self.alphabet)]
                result.append(changed.upper() if letter.isupper() else changed)
            else:
                result.append(letter)
        return ''.join(result)

    def encode(self, text):
        return self._convert(text, 1)

    def decode(self, text):
        return self._convert(text, -1)
