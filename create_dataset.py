import pandas as pd
from tqdm import tqdm
import os

from utils.eaf_to_dataset import eaf_to_csv
from utils.make_transliterated_dataset import make_transliterated_dataset
from utils.cutting_audio import cut_data_into_audio

for name in tqdm(os.listdir('data/pairs')):
    if f'{name}_item.csv' not in os.listdir(f'data/dataset/'):
        print(name)
        # eaf_to_csv(f'data/pairs/{name}/{name}.txt')
        # make_transliterated_dataset(name)
        cut_data_into_audio(name)

full_dataset = pd.DataFrame()
for name in os.listdir('data/dataset'):
    if 'csv' in name and 'full_dataset' not in name:
        data_temp = pd.read_csv(f'data/dataset/{name}')
        full_dataset = pd.concat([full_dataset, data_temp])
full_dataset = full_dataset.drop(columns=['start', 'end'])
full_dataset = full_dataset.rename(columns={'sentence_transliterated': 'target'})
full_dataset["id"] = range(0, len(full_dataset))

full_dataset.loc[full_dataset.speaker.isin(['Zinon Viktorovich', 'PorPor']),
                 'class'] = 'test'

valid_ids = full_dataset[~(full_dataset.speaker.isin(['Zinon Viktorovich', 'PorPor']))].sample(n=round(full_dataset.shape[0] * 0.1),
                                                                                   random_state=42)['id'].tolist()
full_dataset.loc[full_dataset['id'].isin(valid_ids), 'class'] = 'validation'
full_dataset.loc[(~(full_dataset['id'].isin(valid_ids))) & (~(full_dataset.speaker.isin(['Zinon Viktorovich', 'PorPor']))), 'class'] = 'train'

full_dataset.to_csv('data/dataset/full_dataset.csv', index=False)