import os
import pandas as pd
from speach import elan
from tqdm import tqdm

def dataframe_from_eaf(path_to_eaf):
    eaf = elan.read_eaf(path_to_eaf)
    annotations = []
    tiers = []
    start_times = []
    end_times = []
    for tier in eaf:
        if 'word-txt-en' in tier.ID:
            for ann in tier:
                annotations.append(ann.text)
                tiers.append(tier.participant)
                start_times.append(ann.from_ts)
                end_times.append(ann.to_ts)
    data_eaf = pd.DataFrame({
        'source': eaf_path.split('/')[-1],
        'tier': tiers,
        'text': annotations,
        'start_time': start_times,
        'end_time': end_times
    })
    return data_eaf

all_dataframes = pd.DataFrame()

corpus_path = '/home/anya/Documents/github projects/data/chuvash_corpus/corpus'
for release in os.listdir(corpus_path):
    for file in tqdm(os.listdir(f'{corpus_path}/{release}')):
        if '.eaf' in file:
            eaf_path = f'{corpus_path}/{release}/{file}'
            all_dataframes = pd.concat([all_dataframes, dataframe_from_eaf(eaf_path)])

all_dataframes.to_csv('.data/corpus_data.csv', index=False)