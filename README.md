# Chu-whisper -- ASR model for Maloe Karachkino dialect of Chuvash

The authors of the project are:

- Andrei Pikhtin
- Anna Grishanova
- Ksenia Vojtova 
- Sofia Khafizova 


This project was completed during the HSE course *Machine learning for low-resource languages*

The model is now available on (huggingface)[https://huggingface.co/ayugrishanova/chu-whisper]


## About the data

Maloe Karachkino dialect of Chuvash is different from standard Chuvash in various respects (see (here)[https://lingconlab.ru/chuvash/] section **Features of the Maloe Karachkino dialect**).

The data for the project comes from the Spoken corpus of MALOE KARACHKINO dialect of Chuvash, available (here)[https://lingconlab.ru/chuvash/]. 

The corpus provides long audios with speaker interviews and ELAN files (.eaf) with the layered transcription in IPA, tokenization, glossing, and translation. We converted the ELAN data into a standard ASR dataset with the following modifications:

- transliteration from IPA into thr Chuvash (cyrillic-based) alphabet (*tërë tërleze larap* -> *тĕрĕ тĕрлесе ларап*)
- normalization of the texts (for example, we normalized non-standard cases of vowel harmony: *aʨazam* -> *ачасем*)
- extraction of Chuvash speech only, inclusing the maximum of two code-switching instances in a row
- cutting the long transcriptions into sentences
- filtering out items shorter than a second
- splitting data into train 80% / test 10% / validation 10%. Data from speakers in test is not included into the train part

An item in the resulting dataset looks like this:

| sentence_number| speaker| is_token_russian| sentence_transliterated| start| end| length| path_to_audio|
|sentence_1|AnfStep|chuvash|хунама ларат пӑхса ҫапла|1.69|3.216|1.526|audio/201___AnfStep_AlevIv_OlgAndr_VM_Semya_ch_0.wav|

The convertion of the .eaf files to the .csv dataset is done by running create_dataset.py


## Existing models

How do existing ASR models for Chuvash work on this dialect?

|model|WER for standard Chuvash|WER on our data|CER for standard Chuvash|CER on out data|
|facebook/wav2vec2-large-xlsr|40.01|96.56||44.58|
|facebook/wav2vec2-xls-r-300m|61|98.96||44.48|
|facebook/wav2vec2-xls-r-1b|29.22|90.78||36.66|
|facebook/mms-1b-all|NA|101.76|NA|54.37|
|SpeechCollector/whisper-chuvash-small|15.4|81.33||41.92|

So, the idea was to fine-tune the last model on our data

The notebooks with the inference experiments are provided in our repository

## Training

We used the Low-Rank Adaptation (LoRA) method for fine-tuning (this)[SpeechCollector/whisper-chuvash-small] model. The notebook with the training experiment is provided in our repository. 

## Results

|model|WER for standard Chuvash|WER on our data|CER for standard Chuvash|CER on out data|
|SpeechCollector/whisper-chuvash-small|15.4|81.33||41.92|
|chu-whisper|NA|76.10|NA|34.69|


# Чувиспер -- ASR модель для Малокарачинского говора чувашского языка


