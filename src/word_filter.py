# src/word_filter.py

from pathlib import Path
import spacy

NLP = spacy.load("en_core_web_sm")

def get_nouns_from_file(file: Path):
    ''' Returns a list of nouns contained within a given text file. '''
    text = file.read_text(encoding='utf-8')
    wordset = NLP(text)
    nouns = [
        word.lemma_.lower()
        for word in wordset
        if word.pos_ in {'NOUN', 'PROPN'} \
        and word.is_alpha
    ]
    return sorted(set(nouns))


