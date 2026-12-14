# nvc-ofnr-ua

**Operationalising Nonviolent Communication: a hybrid BERT architecture for pragmatic conflict detection via knowledge distillation** (робоча назва).

Автори: Олександр Литвиненко, Максим Куземський, Мирослава Кухта (?).

Класифікація українських речень за моделлю ненасильницького спілкування (ННС) М. Розенберга: чотири компоненти OFNR (Observation, Feeling, Need, Request), кожен у «шакальському» (конфліктному) або «жирафовому» (ненасильницькому) вигляді. LLM розмічає 10–20 тис. речень, потім цю розмітку дистилюємо в енкодер (XLM-RoBERTa / ukr-roberta) і перевіряємо на людському тестовому наборі з іншого джерела.

## Структура статті ↔ репозиторій

| Розділ статті | Зошити |
|---|---|
| Part 1. Створення й класифікація навчального датасету | `01`–`05` |
| Part 2. Донавчання XLM-RoBERTa-base / ukr-roberta-base | `06` |
| Part 3. Тестування навченої моделі | `07`–`08` |

## Етапи

| Зошит | Що робить | Вихід |
|---|---|---|
| `01_sources_sampling.ipynb` | завантаження джерел, попередній відбір за маркерами, стратифікація | `data/interim/pool.parquet` |
| `02_segmentation.ipynb` | поділ на речення, контекст (попереднє речення), дедуплікація | `data/interim/sentences.parquet` |
| `03_gold_agreement.ipynb` | вибірка для людської розмітки, узгодженість (α Кріппендорфа, κ Коена) | `data/gold/gold.csv` |
| `04_llm_labeling.ipynb` | промпт за `codebook.md`, розмітка LLM, JSON-вихід, кеш | `data/labeled/<model>.parquet` |
| `05_teacher_eval.ipynb` | порівняння LLM-вчителів із золотим набором, вибір вчителя | таблиця F1 по класах |
| `06_train_encoder.ipynb` | донавчання енкодера (+ лексичні ознаки — «гібрид») | `models/` (не в git) |
| `07_test_ood.ipynb` | тест на людському наборі з іншого джерела; учень / вчитель / правила | таблиці й рисунки |
| `08_error_analysis.ipynb` | матриці помилок, приклади, аналіз за компонентами | рисунки для статті |

Спільний код — у `src/nvc/` (маркери-правила, схема міток, метрики).

## Схема міток

Дві голови (див. `codebook.md`):

- **component**: `O`, `F`, `N`, `R`, `NONE`
- **style**: `jackal`, `giraffe`, `neutral`

Плоска 9-класова схема виводиться з них: `O_jackal` … `R_giraffe` + `NONE`.

## Запуск

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m stanza.download uk   # або в зошиті 02
jupyter lab
```

Навчання — на GPU (перевірено план під RTX 4000 Ada, 12 ГБ: base — fp16, batch 32; large — fp16, batch 8, gradient accumulation).

Ключі API для LLM — у `.env` (не комітиться):

```
ANTHROPIC_API_KEY=...
OPENAI_API_KEY=...
GOOGLE_API_KEY=...
```

## Дані

Сирі й проміжні дані в git не зберігаються (див. `data/README.md`). У git — лише золотий набір і кодекс, коли їх буде узгоджено.

## Розкриття використання ШІ

LLM використовуються як інструмент розмітки (це частина методу) і для допомоги з кодом. Усе задокументовано в статті.
