"""Cellphone Typing (UVa 12526) resolvido com uma trie.

Entrada: vários casos de teste até EOF. Cada caso tem um inteiro N
(1 <= N <= 10^5) seguido de N palavras distintas (minúsculas, até 80 letras).
Saída: para cada caso, a média de teclas pressionadas por palavra, com 2 casas.

Regra do teclado: a primeira letra sempre é digitada. Depois disso, o sistema
completa a palavra sozinho enquanto só existe um caminho possível; uma nova
tecla só é necessária quando o nó atual tem mais de um filho ou quando ele já
é o fim de uma palavra do dicionário.
"""

import sys
from typing import Iterable, Iterator, List


class TrieNode:
    """Um nó na estrutura trie"""

    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        # um dicionário de nós filhos onde chaves são caracteres e os valores são nós
        self.children = {}
        # pode ser o fim de uma palavra
        self.is_end = False


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            # se não encontrado, cria o novo nó na trie
            node = node.children.setdefault(char, TrieNode())
        node.is_end = True

    def keystrokes(self, word: str) -> int:
        """Obtém o total de teclas digitadas para escrever `word`."""
        node = self.root
        # a primeira letra é sempre digitada
        total = 1
        node = node.children[word[0]]

        for char in word[1:]:
            # uma nova tecla só é necessária se há escolha a fazer
            if len(node.children) > 1 or node.is_end:
                total += 1
            node = node.children[char]

        return total


def average_keystrokes(words: List[str]) -> float:
    """Média de teclas pressionadas por palavra do dicionário."""
    tree = Trie()
    for word in words:
        tree.insert(word)
    return sum(tree.keystrokes(word) for word in words) / len(words)


def solve(tokens: Iterable[str]) -> Iterator[str]:
    """Lê os casos de teste de `tokens` e devolve uma linha de saída por caso."""
    it = iter(tokens)
    for n in it:
        words = [next(it) for _ in range(int(n))]
        yield f"{average_keystrokes(words):.2f}"


def main() -> None:
    for line in solve(sys.stdin.read().split()):
        print(line)


if __name__ == "__main__":
    main()
