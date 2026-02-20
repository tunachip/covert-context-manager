from dataclasses import dataclass

class CooccuranceMap:
    ''' Map of word cooccurance across files in a dataset. '''
    occurances: dict
    cooccurances: dict

    def update(self, words: list[str]) -> None:
        for word in words:
            if self.occurances[word] is not None:
                self.occurances[word] += 1
            else:
                self.occurances[word] = 1

        for word in words:
            for pair in words:
                if word == pair:
                    continue
                if self.cooccurances[word][pair] is not None:
                    self.cooccurances[word][pair] += 1
                else:
                    self.cooccurances[word][pair] = 1

