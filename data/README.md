# Дані

| Тека | Що | У git? |
|---|---|---|
| `raw/` | завантажені джерела як є | ні |
| `interim/` | пул, речення після сегментації | ні |
| `labeled/` | розмітка LLM (`<model>.parquet`) | ні |
| `gold/` | людська розмітка (золотий набір, тест) | так, після узгодження |
| `cache/` | кеш відповідей API | ні |

## Джерела (кандидати)

| Джерело | Мова | Розмір | Навіщо | Ліцензія |
|---|---|---|---|---|
| UberText 2.0, підкорпус соцмереж (lang.org.ua/en/ubertext) | uk | 3,27 млрд токенів усього | основний пул живих реплік | звірити |
| `ukr-detect/ukr-toxicity-dataset-seminatural` (HF) | uk | ~21 тис. | конфліктні тексти | звірити |
| `textdetox/uk_paradetox` (HF) | uk | ~3,9 тис. пар | пари токсичне → нейтральне (≈ шакал → жираф) | звірити |
| `textdetox/multilingual_toxicity_dataset`, uk | uk | 5 тис. | токсичні / нетоксичні | openrail++ |
| Conversations Gone Awry (ConvoKit: CGA-CMV-Large, CGA-Wiki) | en → uk | 116 793 коментарі (CMV-Large) | конфліктні дискусії, переклад | звірити |
| PersonaConflicts (github.com/mitmedialab/persona-conflicts-corpus-emnlp-2025) | en → uk | 5 772 діалоги | міжособистісні конфлікти, людська розмітка ННС на частині | MIT |
| `thomasgauthier/observation_or_evaluation` (HF) | en | 1 448 | додатковий тест для компонента O | Apache-2.0 |

**Тестовий набір для Part 3 має бути з іншого джерела, ніж навчальний**, і розмічений людьми.
