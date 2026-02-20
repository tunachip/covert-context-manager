from word_filter import get_nouns_from_file
from concept_distance import CooccuranceMap

co_map = CooccuranceMap()

nouns = get_nouns_from_file("./test.txt")

co_map.update(nouns)
