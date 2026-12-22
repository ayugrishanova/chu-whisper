from pydub import AudioSegment
import pandas as pd

def cut_data_into_audio(name):
    dataset = pd.read_csv(f'data/pairs/{name}/{name}_transliteration.csv')

    data_for_cutting = dataset.sort_values(by='start').groupby(['sentence_number', 'speaker', 'is_token_russian', 'sentence_transliterated']).agg({
            'start': 'min',
            'end': 'max'
        }).sort_values(by='start').reset_index()
    data_for_cutting['length'] = data_for_cutting.end - data_for_cutting.start
    data_for_cutting = data_for_cutting[(data_for_cutting.length > 1) & (data_for_cutting.is_token_russian == 'chuvash')]
    paths = []
    for i in range(data_for_cutting.shape[0]):
        try:
            audio = AudioSegment.from_wav(f"data/pairs/{name}/{name}.wav")
        except:
            try:
                audio = AudioSegment.from_wav(f"data/pairs/{name}/{name}.WAV")
            except:
                audio = AudioSegment.from_wav(f"data/pairs/{name}/{name}.m4a")
        start = data_for_cutting.iloc[i].start * 1000
        end = data_for_cutting.iloc[i].end * 1000
        cut_audio = audio[start:end]
        exp_path = f"data/dataset/audio/{name}_{i}.wav"
        cut_audio.export(exp_path, format="wav")
        paths.append(f'audio/{name}_{i}.wav')
    data_for_cutting['path_to_audio'] = paths
    data_for_cutting.to_csv(f'data/dataset/{name}_item.csv', index=False)