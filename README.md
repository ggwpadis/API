# Online Shop API

Учебный REST API интернет-магазина на FastAPI.

## Возможности
- LIST: `GET /products`
- DETAIL: `GET /products/{product_id}`
- CREATE: `POST /products`
- UPDATE: `PUT /products/{product_id}`
- DELETE: `DELETE /products/{product_id}`
- Демонстрация ошибок: `GET /test-errors/500` и `GET /test-errors/502`

## Установка (Windows)
```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Запуск API
```bash
python -m uvicorn app.main:app --reload
```
Откройте Swagger: http://127.0.0.1:8000/docs

## Запуск автотестов
Закройте вручную запущенный сервер, если он занимает порт 8000, затем выполните:
```bash
python -m pytest --html=docs/test_report.html --self-contained-html
```
Тестовая фикстура автоматически запускает API и останавливает его после тестов.

## Пример тела запроса для POST /products
```json
{
  "name": "Wireless Mouse",
  "description": "Беспроводная компьютерная мышь",
  "price": 1500,
  "in_stock": true
}
```

Данные хранятся в оперативной памяти и сбрасываются после перезапуска приложения.
Маршруты `/test-errors/500` и `/test-errors/502` предназначены только для демонстрации обработки ошибок в учебной работе.
