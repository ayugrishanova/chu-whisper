import pandas as pd

def eaf_to_csv(path):
    eaf_file = pd.read_csv(path,
                        sep='\t', encoding='utf-8', on_bad_lines="warn",
                        header=None, names=["tier", "speaker", 'start', 'end', 'text', 'file']).drop([0, 1])
    eaf_file['file'] = path[:-4]
    eaf_file['speaker'] = eaf_file['speaker'].fillna('no data')
    sentences = eaf_file[(eaf_file.tier.str.contains('word-txt-en')) | eaf_file.tier.str.contains('word-txt-ru')].rename(columns={"text": "sentence"}).drop(columns=['tier'])
    translations = eaf_file[eaf_file.tier.str.contains('phrase-gls-ru')].rename(columns={"text": "translation"}).drop(columns=['tier'])
    tokens = eaf_file[eaf_file.tier.str.contains('word-txt-cv-Latn')].rename(columns={"text": "token"}).drop(columns=['tier'])
    morphs_u = eaf_file[(eaf_file.tier.str.contains('morph-cf-cv-Latn-RU-fonipa')) & ~(eaf_file.tier.str.contains('NEW'))].rename(columns={"text": "underlying_morph"})
    morphs_s = eaf_file[(eaf_file.tier.str.contains('morph-txt-cv-Latn-RU-fonipa')) & ~(eaf_file.tier.str.contains('NEW'))].rename(columns={"text": "surface_morph"}).drop(columns=['tier'])
    glosses = eaf_file[(eaf_file.tier.str.contains('morph-gls-en')) & ~(eaf_file.tier.str.contains('NEW'))].rename(columns={"text": "gloss"})
    morphs_glosses = pd.merge(morphs_u, glosses, how='left', on=['speaker', 'start', 'end', 'file'],
            validate='one_to_one').drop(columns=['tier_x', 'tier_y'])
    morphs_glosses = pd.merge(morphs_glosses, morphs_s, how='left', on=['speaker', 'start', 'end', 'file'],
            validate='one_to_one')
    sentences_translations = pd.merge(sentences, translations, how='left', on=['speaker', 'start', 'end', 'file'],
            validate='one_to_one')

    full_dataset = pd.DataFrame()
    for i in range(tokens.shape[0]):
        mask_morph = (morphs_glosses.start >= tokens.iloc[i].start) & (morphs_glosses.end <= tokens.iloc[i].end) & (morphs_glosses.speaker == tokens.iloc[i].speaker)
        mask_sentence = (sentences_translations.start <= tokens.iloc[i].start) & (sentences_translations.end >= tokens.iloc[i].end) & (sentences_translations.speaker == tokens.iloc[i].speaker)

        morphs_mini = morphs_glosses[mask_morph]

        sentences_mini = sentences_translations[mask_sentence]
        
        
        if morphs_mini.shape[0] == 0:
            tokens_mini = tokens[tokens.index == tokens.iloc[i].name]
            tokens_mini['underlying_morph'] = ''
            tokens_mini['surface_morph'] = ''
            tokens_mini['gloss'] = ''
            try:
                tokens_mini['sentence'] = sentences_mini.iloc[0].sentence
                tokens_mini['translation'] = sentences_mini.iloc[0].translation
            except:
                tokens_mini['sentence'] = ''
                tokens_mini['translation'] = ''
            full_dataset = pd.concat([full_dataset, tokens_mini])
        else:
            morphs_mini['token'] = tokens.iloc[i].token
            try:
                morphs_mini['sentence'] = sentences_mini.iloc[0].sentence
                morphs_mini['translation'] = sentences_mini.iloc[0].translation
            except:
                morphs_mini['sentence'] = ''
                morphs_mini['translation'] = ''
            full_dataset = pd.concat([full_dataset, morphs_mini])
    full_dataset.to_csv(path[:-4]+'.csv', index=False)