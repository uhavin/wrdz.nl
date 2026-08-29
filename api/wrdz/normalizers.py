import abc
import string
from typing import Type
import unicodedata


class Normalizer(abc.ABC):
    @abc.abstractmethod
    def normalize(self, value: str) -> str:
        return value


class Lowercase(Normalizer):
    def normalize(self, value: str) -> str:
        return value.lower()


class Punctuation(Normalizer):
    remove_punctuation = str.maketrans("", "", string.punctuation)

    def normalize(self, value: str) -> str:
        return value.translate(self.remove_punctuation)


class Accents(Normalizer):
    def normalize(self, value: str) -> str:
        normalized = "".join(
            c
            for c in unicodedata.normalize("NFD", value)
            if not unicodedata.combining(c)
        )
        return normalized


class DutchIJ(Normalizer):
    def normalize(self, value: str) -> str:
        return value.replace("ij", "y")


CHAIN_NL: tuple[Type[Normalizer]] = (Lowercase, Punctuation, Accents, DutchIJ)


def normalize_nl(word: str):
    nrms_nl = [norm() for norm in CHAIN_NL]
    for nrm in nrms_nl:
        word = nrm.normalize(word)
    return word
