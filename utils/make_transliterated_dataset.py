import re
import pandas as pd

trans = {
    'a': 'а',
    'b': 'п',
    'v': 'в',
    'g': 'к',
    'd': 'т',
    'ʐ': 'ж',
    'ʑ': 'ҫ',
    'z': 'с',
    'i': 'и',
    'j': 'й',
    'ʲ': '',
    'k': 'к',
    'ë': 'ĕ',
    'l': 'л',
    'm': 'м',
    'n': 'н',
    'o': 'у',
    'p': 'п',
    'r': 'р',
    's': 'с',
    'ɕ': 'ҫ',
    't': 'т',
    'u': 'у',
    # 'x': 'х',
    'ʨ': 'ч',
    'ʂ': 'ш',
    'ɨ': 'ы',
    'e': 'е',
    'ə': 'ӑ',
    'ø': 'ӳ',
    'ʥ': 'ч',
    'f': 'ф'
    # ###
}

def transliterate(before, capitalize=False):
    after = ''
    before = str(before)
    before = str(before).replace('tɕ', 'ч')
    before = re.sub('(?<=\\b)je', 'э', before)
    before = re.sub('(?<=\\b)me(?=\\b)', 'мĕн', before)
    before = re.sub('k(?=\\b)', 'х', before)
    before = re.sub('(?<=\\b)geroj', 'герой', before)
    before = re.sub('(?<=\\b)gruʂ', 'груш', before)
    words = before.split()
    new_before = []
    for word in words:
        if 'zam' in word:
            word = re.sub('zam', 'сем', word)
            before_sem = re.search('.*сем', word).group()
            after_sem = re.search('(?<=сем).*()', word).group().replace('a', 'e')
            new_before.append(before_sem + after_sem)
        else:
            new_before.append(word)
    before = ' '.join(new_before)
    for _ in before:
        if _.lower() in trans:
            if _.islower():
                after += trans[_.lower()]
            else:
                after += trans[_.lower()].upper()
        else:
            after += _
    if capitalize:
        return after[0].upper() + after[1:].lower()
    else:
        return after
    

def make_transliterated_dataset(name):
    dataset = pd.read_csv(f'data/pairs/{name}/{name}.csv')

    dataset['sentence_transliterated'] = dataset.sentence.apply(transliterate)
    dataset.to_csv(f'data/pairs/{name}/{name}_transliteration.csv', index=False)