import pandas as pd
from tqdm import tqdm
import string
import re
import os

trans = {
    'a': 'а',
    'b': 'п',
    'v': 'в',
    'g': 'к',
    'd': 'т',
    'ʐ': 'ш',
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
    'ʨ': 'ч',
    'ʂ': 'ш',
    'ɨ': 'ы',
    'e': 'е',
    'ə': 'ӑ',
    'ø': 'ӳ',
    'ʥ': 'ч',
    'f': 'ф',
    'ʦ': 'ц',
    'h': 'х',
    'X': 'Х',
    'x': 'х',
    'y': 'у'
    # ###
}

def transliterate(loc):
    if type(loc.surface_morph_transliterated) == str:
        return loc.surface_morph_transliterated
    if loc.is_token_russian == 'russian':
        return loc.surface_morph
    after = ''
    if type(loc.surface_morph) != str:
        before = str(loc.token)
    else:
        before = str(loc.surface_morph)
    before = str(before).replace('tɕ', 'ч')
    before = re.sub('(?<=\\b)je', 'э', before)
    before = re.sub('(?<=\\b)me(?=\\b)', 'мĕн', before)
    before = re.sub('k(?=\\b)', 'х', before)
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
    if after == 'нан':
        return str(loc.token)
    else:
        return after
def is_russian_token(loc):
    if type(loc) != str:
        return 'russian'
    loc = str(loc).translate(str.maketrans("", "", string.punctuation))
    cyr = 0
    punct = 0
    i = 0
    for _ in str(loc.replace(' ', '')):
        if (ord(_) >= 1040) and (ord(_) <= 1103):
            cyr += 1
        if str(loc) in string.punctuation:
            punct += 1
        i += 1
    if punct == i:
        return 'punctuation'
    elif i - cyr < 3 and i > 2:
        return 'russian'
    elif i == cyr:
        return 'russian'
    else:
        return 'chuvash'
def sentence_group_function(loc):
    loc = list(map(lambda x: str(x),
                   loc.tolist()))
    return ' '.join(loc).replace('- ', '').replace(' -', '').replace(' =', ' ')
borrowings = pd.read_csv('utils/borrowings.csv')
    

def make_transliterated_dataset(name):
    dataset = pd.read_csv(f'data/pairs/{name}/{name}.csv')
    dataset['is_token_russian'] = dataset.token.apply(is_russian_token)
    dataset = dataset.merge(borrowings, how='left')
    dataset['surface_morph_transliterated'] = dataset.apply(transliterate, axis=1)

    chuvash_sentence = True
    sentences = []
    sentence_i = 0
    r_sentence_i = 0
    last_sentence = dataset.iloc[0].sentence
    count_russian = 0
    for i in tqdm(range(dataset.shape[0])):
        if chuvash_sentence:
            if dataset.iloc[i].is_token_russian in ['chuvash', 'punctuation']:
                count_russian = 0
                if last_sentence == dataset.iloc[i].sentence:
                    sentences.append(f'sentence_{sentence_i}')
                else:
                    sentence_i += 1
                    last_sentence = dataset.iloc[i].sentence
                    sentences.append(f'sentence_{sentence_i}')
            else:
                count_russian += 1
                if count_russian > 2:
                    sentences.append(f'russian_sentence_{r_sentence_i}')
                    chuvash_sentence = False
                    sentence_i += 1
                else:
                    if last_sentence == dataset.iloc[i].sentence:
                        sentences.append(f'sentence_{sentence_i}')
                    else:
                        sentence_i += 1
                        last_sentence = dataset.iloc[i].sentence
                        sentences.append(f'sentence_{sentence_i}')
        else:
            if dataset.iloc[i].is_token_russian in ['russian', 'punctuation']:
                if last_sentence == dataset.iloc[i].sentence:
                    sentences.append(f'russian_sentence_{r_sentence_i}')
                else:
                    r_sentence_i += 1
                    last_sentence = dataset.iloc[i].sentence
                    sentences.append(f'russian_sentence_{r_sentence_i}')
            else:
                sentences.append(f'sentence_{sentence_i}')
                last_sentence = dataset.iloc[i].sentence
                chuvash_sentence = True
                r_sentence_i += 1
                count_russian = 0
    dataset['sentence_number'] = sentences
    dataset['sentence_transliterated'] = dataset.groupby(['sentence_number']).surface_morph_transliterated.transform(sentence_group_function)
    dataset['sentence_transliterated'] = dataset.sentence_transliterated.apply(
        lambda x: x.replace('nan', '').replace('  ', ' ').strip()
    )
    
    dataset.to_csv(f'data/pairs/{name}/{name}_transliteration.csv', index=False)