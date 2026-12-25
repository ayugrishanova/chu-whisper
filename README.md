Версия по-русски ниже

# Chu-whisper -- ASR model for Maloe Karachkino dialect of Chuvash

The authors of the project are:

- Andrei Pikhtin
- Anna Grishanova
- Ksenia Voytova 
- Sofia Khafizova 


This project was completed during the HSE course *Machine learning for low-resource languages*

The model is now available on [huggingface](https://huggingface.co/ayugrishanova/chu-whisper)


## About the data

Maloe Karachkino dialect of Chuvash is different from standard Chuvash in various respects (see [here](https://lingconlab.ru/chuvash/) section **Features of the Maloe Karachkino dialect**).

The data for the project comes from the Spoken corpus of MALOE KARACHKINO dialect of Chuvash, available [here](https://lingconlab.ru/chuvash/). 

The corpus provides long audios with speaker interviews and ELAN files (.eaf) with the layered transcription in IPA, tokenization, glossing, and translation. We converted the ELAN data into a standard ASR dataset with the following modifications:

- transliteration from IPA into thr Chuvash (cyrillic-based) alphabet (*tërë tërleze larap* -> *тĕрĕ тĕрлесе ларап*)
- normalization of the texts (for example, we normalized non-standard cases of vowel harmony: *aʨazam* -> *ачасем*)
- extraction of Chuvash speech only, inclusing the maximum of two code-switching instances in a row
- cutting the long transcriptions into sentences
- filtering out items shorter than a second
- splitting data into train 80% / test 10% / validation 10%. Data from speakers in test is not included into the train part

An item in the resulting dataset looks like this:

| sentence_number | speaker | is_token_russian | sentence_transliterated | start | end | length | path_to_audio | class	|
|---|---|---|---|---|---|---|---|---|
| sentence_1 | AnfStep | chuvash | хунама ларат пӑхса ҫапла | 1.69 | 3.216 | 1.526 | audio/201___AnfStep_AlevIv_OlgAndr_VM_Semya_ch_0.wav |	train	|

The convertion of the .eaf files to the .csv dataset is done by running create_dataset.py


## Existing models

How do existing ASR models for Chuvash work on this dialect?

| Model | WER for standard Chuvash | WER on our data | CER for standard Chuvash | CER on our data |
|---|---|---|---|---|
| [facebook/wav2vec2-large-xlsr](https://huggingface.co/anton-l/wav2vec2-large-xlsr-53-chuvash) | 40.01 | 96.56 | NA | 44.58 |
| [facebook/wav2vec2-xls-r-300m](https://huggingface.co/infinitejoy/wav2vec2-large-xls-r-300m-chuvash) | 60.31 | 98.96 | 15.08 | 44.48 |
| [facebook/wav2vec2-xls-r-1b](https://huggingface.co/sammy786/wav2vec2-xlsr-chuvash) | 27.81 | 90.78 | 5.79 | 36.66 |
| [facebook/mms-1b-all](https://huggingface.co/facebook/mms-1b-all) | NA | 101.76 | NA | 54.37 |
| [SpeechCollector/whisper-chuvash-small](https://huggingface.co/SpeechCollector/whisper-chuvash-small) | 20.3 | 81.33 | 5.35 | 41.92 |

So, the idea was to fine-tune the last model on our data

The notebooks with the inference experiments are provided in our repository

## Training

We used the Low-Rank Adaptation (LoRA) method for fine-tuning (this)[SpeechCollector/whisper-chuvash-small] model. The notebook with the training experiment is provided in our repository. 

## Results

| Model | WER for standard Chuvash | WER on our data | CER for standard Chuvash | CER on our data |
|---|---|---|---|---|
| SpeechCollector/whisper-chuvash-small | 20.3 | 81.33 | 5.35 | 41.92 |
| chu-whisper | NA | 76.10 | NA | 34.69 |


# Чувиспер -- ASR модель для Малокарачинского говора чувашского языка

Авторы проекта:

- Андрей Пихтин
- Анна Гришанова
- Ксения Войтова
- Софья Хафизова

Данный проект был выполнен на магистерском курсе «Машинное обучение для малоресурсных языков» в ВШЭ.
Модель доступна на [huggingface](https://huggingface.co/ayugrishanova/chu-whisper)

## Про данные

Малокарачкинский диалект чувашского языка отличается от стандартного чувашского по ряду признаков (см. [здесь](https://lingconlab.ru/chuvash/), раздел Особенности малокарачкинского диалекта).

Данные для проекта взяты из корпуса устной речи малокарачкинского диалекта чувашского языка, доступного [здесь](https://lingconlab.ru/chuvash/).

В корпусе есть длинные аудиозаписи интервью с носителями и файлы ELAN (.eaf) с многослойной транскрипцией в МФА, токенизацией, глоссированием и переводом. Мы преобразовали данные ELAN в стандартный набор данных для ASR со следующими изменениями:

- транслитерация из МФА в чувашский алфавит (на основе кириллицы) (*tërë tërleze larap* -> *тĕрĕ тĕрлесе ларап*)
- нормализация текстов (например, мы нормализовали нестандартные случаи гармонии гласных: *aʨazam* -> *ачасем*)
- выделение только чувашской речи, включая не более двух случаев код-свитчинга подряд
- разбор длинных транскрипций на предложения
- фильтер элементов короче одной секунды
- разделение данных на train 80% / test 10% / validation 10%. Данные дикторов из test не включаются в train-часть

Элемент в полученном наборе данных выглядит следующим образом:

| sentence_number | speaker | is_token_russian | sentence_transliterated | start | end | length | path_to_audio | class	|
|---|---|---|---|---|---|---|---|---|
| sentence_1 | AnfStep | chuvash | хунама ларат пӑхса ҫапла | 1.69 | 3.216 | 1.526 | audio/201___AnfStep_AlevIv_OlgAndr_VM_Semya_ch_0.wav |	train	|

Преобразование файлов .eaf в .csv-набор данных выполняется запуском create_dataset.py

## Существующие модели

Как существующие ASR-модели для чувашского распознают исследуемый говор?

| модель | WER для стандартного чувашского | WER на наших данных | CER для стандартного чувашского | CER на наших данных |
|---|---|---|---|---|
| [facebook/wav2vec2-large-xlsr](https://huggingface.co/anton-l/wav2vec2-large-xlsr-53-chuvash) | 40.01 | 96.56 | NA | 44.58 |
| [facebook/wav2vec2-xls-r-300m](https://huggingface.co/infinitejoy/wav2vec2-large-xls-r-300m-chuvash) | 60.31 | 98.96 | 15.08 | 44.48 |
| [facebook/wav2vec2-xls-r-1b](https://huggingface.co/sammy786/wav2vec2-xlsr-chuvash) | 27.81 | 90.78 | 5.79 | 36.66 |
| [facebook/mms-1b-all](https://huggingface.co/facebook/mms-1b-all) | NA | 101.76 | NA | 54.37 |
| [SpeechCollector/whisper-chuvash-small](https://huggingface.co/SpeechCollector/whisper-chuvash-small) | 20.3 | 81.33 | 5.35 | 41.92 |

Таким образом, идея заключалась в дообучении последней модели на наших данных

Тетради с экспериментами по инференсу предоставлены в нашем репозитории

## Обучение

Мы использовали метод Low-Rank Adaptation (LoRA) для дообучения [этой](SpeechCollector/whisper-chuvash-small) модели. Тетрадь с экспериментом по обучению предоставлен в нашем репозитории.

## Результаты

| Model | WER стандартного чувашского | WER на наших данных | CER для стандартного чувашского | CER на наших данных |
|---|---|---|---|---|
| SpeechCollector/whisper-chuvash-small | 20.3 | 81.33 | 5.35 | 41.92 |
| chu-whisper | NA | 76.10 | NA | 34.69 |


