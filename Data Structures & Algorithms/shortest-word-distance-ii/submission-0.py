from typing import List

class WordDistance:
    def __init__(self, words: List[str]):
        self.words = words

    def shortest(self, word1: str, word2: str) -> int:
        last_word1 = -1
        last_word2 = -1
        answer = float("inf")

        for i, word in enumerate(self.words):
            if word == word1:
                last_word1 = i

            if word == word2:
                last_word2 = i

            # We have seen both words
            if last_word1 != -1 and last_word2 != -1:
                distance = abs(last_word1 - last_word2)
                answer = min(answer, distance)

        return answer