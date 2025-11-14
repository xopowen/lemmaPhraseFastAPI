# LemmaPhrase FastAPI

FastAPI сервис для лемматизации русских фраз. Принимает список фраз на русском языке и возвращает их лемматизированные версии (нормальная форма слов без стоп-слов).

## 📋 Описание

Сервис предназначен для обработки русских текстовых фраз с целью:
- Приведения слов к нормальной форме (лемматизация)
- Удаления служебных слов (предлоги, союзы, частицы)
- Обработки списков фраз в пакетном режиме

## 🛠 Технологический стек

- **Python 3.10+**
- **FastAPI** - веб-фреймворк
- **pymorphy2** - морфологический анализатор для русского языка
- **uvicorn** - ASGI сервер
- **Docker** - контейнеризация

## 🚀 Быстрый старт

### Локальная установка

1. **Клонируйте репозиторий:**
```bash
git clone <repository-url>
cd lemmaPhraseFastAPI
```

2. **Создайте виртуальное окружение:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

3. **Установите зависимости:**
```bash
pip install -r requirements.txt
```

4. **Создайте файл `.env` в корне проекта:**
```env
PROJECT_NAME=LemmaPhrase API
API_V1_STR=/api/v1
AUTH_KEY=your-secret-auth-key
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
MASK_LEN_LIST_PHRASE=1000
```

5. **Запустите сервер:**
```bash
python run_server.py
```

Или для разработки с автоперезагрузкой:
```bash
python app/main.py
```

Сервер будет доступен по адресу: `http://localhost:8080`

## 🐳 Запуск через Docker

### Docker Compose (рекомендуется)

1. **Создайте файл `.env`** (см. выше)

2. **Запустите контейнер:**
```bash
docker-compose up -d
```

3. **Проверьте статус:**
```bash
docker-compose ps
```

4. **Просмотр логов:**
```bash
docker-compose logs -f app
```

5. **Остановка:**
```bash
docker-compose down
```

### Docker (без compose)

1. **Соберите образ:**
```bash
docker build -t lemma-phrase-api .
```

2. **Запустите контейнер:**
```bash
docker run -d \
  --name lemmaPhraseAPI \
  -p 8070:8080 \
  --env-file .env \
  lemma-phrase-api
```

## 📡 API Документация

### Базовый URL
```
http://localhost:8080/api/v1
```

### Эндпоинты

#### POST `/api/v1/lemma-ru-phrase`

Лемматизация списка русских фраз.

**Заголовки:**
```
Authorization: your-secret-auth-key
Content-Type: application/json
```

**Тело запроса:**
```json
{
  "list": [
    {
      "phrase": "купить красную машину в Москве"
    },
    {
      "phrase": "продаю старый диван"
    }
  ]
}
```

**Ответ (200 OK):**
```json
{
  "list": [
    {
      "phrase": "купить красную машину в Москве",
      "lemma": "купить красный машина москва"
    },
    {
      "phrase": "продаю старый диван",
      "lemma": "продавать старый диван"
    }
  ]
}
```

**Ограничения:**
- Максимальное количество фраз в одном запросе: 1000 (настраивается через `MASK_LEN_LIST_PHRASE`)
- При превышении лимита возвращается: `"too long"` (200 OK)

**Ошибки:**
- `401 Unauthorized` - неверный или отсутствующий ключ авторизации

### Интерактивная документация

После запуска сервера доступна автоматическая документация:
- **Swagger UI:** `http://localhost:8080/api/v1/openapi.json`
- **ReDoc:** `http://localhost:8080/docs` (если настроено)

## ⚙️ Конфигурация

Все настройки задаются через переменные окружения в файле `.env`:

| Переменная | Описание | По умолчанию |
|------------|----------|--------------|
| `PROJECT_NAME` | Название проекта | - |
| `API_V1_STR` | Префикс API | `/api/v1` |
| `AUTH_KEY` | Ключ авторизации для API | - |
| `SECRET_KEY` | Секретный ключ | - |
| `ALGORITHM` | Алгоритм шифрования | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Время жизни токена (мин) | `30` |
| `MASK_LEN_LIST_PHRASE` | Максимальное количество фраз в запросе | `1000` |

## 📁 Структура проекта

```
lemmaPhraseFastAPI/
├── app/
│   ├── api/
│   │   └── v1.py              # API эндпоинты
│   ├── config/
│   │   └── config.py           # Конфигурация приложения
│   ├── core/
│   │   └── middleware.py       # Middleware (Auth, Security Headers)
│   ├── schemas/
│   │   └── lemma_types.py      # Pydantic схемы данных
│   ├── services/
│   │   └── lematization.py     # Сервис лемматизации (singleton)
│   └── main.py                 # Точка входа приложения
├── docker-compose.yml          # Docker Compose конфигурация
├── Dockerfile                  # Docker образ
├── requirements.txt            # Python зависимости
├── run_server.py              # Скрипт запуска для продакшена
└── README.md                   # Документация
```

## 🔒 Безопасность

Проект включает следующие меры безопасности:

1. **Авторизация через заголовок** - все запросы требуют `Authorization` заголовок
2. **Security Headers** - автоматическое добавление заголовков безопасности:
   - `X-Content-Type-Options: nosniff`
   - `X-Frame-Options: DENY`
   - `X-XSS-Protection: 1; mode=block`
   - `Referrer-Policy: strict-origin-when-cross-origin`
3. **CORS** - настроен для работы с фронтендом
4. **GZip** - сжатие ответов для запросов > 1000 байт

## 🎯 Особенности реализации

- **Singleton паттерн** для `LemmaPhrase` - `MorphAnalyzer` занимает ~15Мб памяти, поэтому используется один экземпляр на все запросы
- **Стоп-слова** - автоматически удаляются предлоги, союзы и частицы
- **Регулярные выражения** - извлечение только русских слов (кириллица)
- **Пакетная обработка** - обработка списка фраз в одном запросе

## 📝 Примеры использования

### cURL

```bash
curl -X POST "http://localhost:8080/api/v1/lemma-ru-phrase" \
  -H "Authorization: your-secret-auth-key" \
  -H "Content-Type: application/json" \
  -d '{
    "list": [
      {"phrase": "ищу работу программистом"},
      {"phrase": "продаю квартиру в центре"}
    ]
  }'
```

### Python

```python
import requests

url = "http://localhost:8080/api/v1/lemma-ru-phrase"
headers = {
    "Authorization": "your-secret-auth-key",
    "Content-Type": "application/json"
}
data = {
    "list": [
        {"phrase": "купить новый телефон"},
        {"phrase": "сдам квартиру на длительный срок"}
    ]
}

response = requests.post(url, json=data, headers=headers)
print(response.json())
```

### JavaScript (fetch)

```javascript
const response = await fetch('http://localhost:8080/api/v1/lemma-ru-phrase', {
  method: 'POST',
  headers: {
    'Authorization': 'your-secret-auth-key',
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    list: [
      { phrase: 'купить красную машину' },
      { phrase: 'продаю старый диван' }
    ]
  })
});

const result = await response.json();
console.log(result);
```

## 🧪 Тестирование

Для проверки работоспособности сервиса:

```bash
# Проверка здоровья сервера (если настроен healthcheck)
curl http://localhost:8080/

# Тестовый запрос
curl -X POST "http://localhost:8080/api/v1/lemma-ru-phrase" \
  -H "Authorization: your-secret-auth-key" \
  -H "Content-Type: application/json" \
  -d '{"list": [{"phrase": "тестовая фраза"}]}'
```

## 📦 Зависимости

Основные зависимости проекта:
- `fastapi==0.121.1` - веб-фреймворк
- `pymorphy2==0.9.1` - морфологический анализатор
- `pymorphy2-dicts-ru==2.4.417127.4579844` - словари для русского языка
- `uvicorn==0.38.0` - ASGI сервер
- `pydantic==2.12.4` - валидация данных
- `python-dotenv==1.2.1` - загрузка переменных окружения

Полный список зависимостей см. в `requirements.txt`

## 🚧 Разработка

### Запуск в режиме разработки

```bash
python app/main.py
```

Режим разработки включает:
- Автоперезагрузку при изменении кода
- Подробное логирование
- Порт: `8080`

### Запуск в продакшене

```bash
python run_server.py
```

Продакшен режим:
- 4 воркера для обработки запросов
- Без автоперезагрузки
- Включено логирование доступа

## 📄 Лицензия

[Указать лицензию, если есть]

## 👥 Авторы

[Указать авторов проекта]

## 🔗 Полезные ссылки

- [FastAPI документация](https://fastapi.tiangolo.com/)
- [pymorphy2 документация](https://pymorphy2.readthedocs.io/)
- [Docker документация](https://docs.docker.com/)

