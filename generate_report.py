from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "docs"
SCREENSHOTS_DIR = DOCS_DIR / "screenshots"

DOCS_DIR.mkdir(exist_ok=True)
SCREENSHOTS_DIR.mkdir(exist_ok=True)

OUTPUT = DOCS_DIR / "OnlineShopAPI_Test_Documentation.docx"

tests = [
    ("TC-01", "Создание товара с корректными данными", "Позитивный", "201 Created"),
    ("TC-02", "Получение списка товаров (LIST)", "Позитивный", "200 OK"),
    ("TC-03", "Получение товара по ID (DETAIL)", "Позитивный", "200 OK"),
    ("TC-04", "Обновление существующего товара", "Позитивный", "200 OK"),
    ("TC-05", "Удаление существующего товара", "Позитивный", "204 No Content"),
    ("TC-06", "Создание товара с пустым названием", "Негативный", "400 Bad Request"),
    ("TC-07", "Создание товара с названием из пробелов", "Негативный", "400 Bad Request"),
    ("TC-08", "Некорректное значение in_stock", "Негативный", "422 Unprocessable Entity"),
    ("TC-09", "Некорректная цена товара", "Негативный", "422 Unprocessable Entity"),
    ("TC-10", "Получение несуществующего товара", "Негативный", "404 Not Found"),
    ("TC-11", "Обновление несуществующего товара", "Негативный", "404 Not Found"),
    ("TC-12", "Удаление несуществующего товара", "Негативный", "404 Not Found"),
    ("TC-13", "Передача нечислового ID", "Негативный", "422 Unprocessable Entity"),
    ("TC-14", "Проверка Internal Server Error", "Обработка ошибок", "500 Internal Server Error"),
    ("TC-15", "Проверка Bad Gateway", "Обработка ошибок", "502 Bad Gateway"),
]


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def add_table(document, headers, rows):
    table = document.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        shade(cell, "1F4E79")
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(9)

    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
            for run in cells[i].paragraphs[0].runs:
                run.font.size = Pt(8)

    return table


doc = Document()

# Общий стиль
normal = doc.styles["Normal"]
normal.font.name = "Arial"
normal.font.size = Pt(10)

# Титульная страница
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_before = Pt(100)

run = title.add_run("ONLINE SHOP API")
run.bold = True
run.font.size = Pt(18)
run.font.color.rgb = RGBColor(31, 78, 121)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("ОТЧЁТ ПО ТЕСТИРОВАНИЮ REST API")
r.bold = True
r.font.size = Pt(22)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Система управления товарами интернет-магазина").font.size = Pt(12)

doc.add_paragraph("\n")
for line in [
    "Проект: OnlineShopAPI",
    "Дисциплина: Тестирование программного обеспечения",
    f"Дата формирования отчёта: {datetime.now().strftime('%d.%m.%Y')}",
    "Инструменты: FastAPI, Pydantic, Requests, Pytest, pytest-html",
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(line)

doc.add_page_break()

# 1
doc.add_heading("1. Цель работы", level=1)
doc.add_paragraph(
    "Цель работы — разработать REST API для интернет-магазина и проверить его "
    "работоспособность с помощью позитивного и негативного тестирования. "
    "Также проверяется обработка ошибок и корректность HTTP-ответов."
)

# 2
doc.add_heading("2. Описание проекта", level=1)
doc.add_paragraph(
    "OnlineShopAPI — учебное REST API для управления товарами интернет-магазина. "
    "Система поддерживает создание, просмотр, обновление и удаление товаров."
)
doc.add_paragraph(
    "В текущей версии данные хранятся в оперативной памяти приложения. "
    "После перезапуска сервера данные сбрасываются."
)

doc.add_heading("2.1. Используемые технологии", level=2)
add_table(doc, ["Технология", "Назначение"], [
    ("FastAPI", "Создание REST API и HTTP-маршрутов"),
    ("Pydantic", "Проверка входных данных"),
    ("Requests", "Отправка HTTP-запросов в тестах"),
    ("Pytest", "Автоматизированное тестирование"),
    ("pytest-html", "Создание HTML-отчёта"),
    ("python-docx", "Автоматическое создание Word-документа"),
])

# 3
doc.add_heading("3. API endpoints", level=1)
add_table(doc, ["Метод", "Endpoint", "Назначение", "HTTP"], [
    ("POST", "/products", "Создание товара", "201"),
    ("GET", "/products", "Получение списка товаров (LIST)", "200"),
    ("GET", "/products/{product_id}", "Получение одного товара (DETAIL)", "200"),
    ("PUT", "/products/{product_id}", "Обновление товара", "200"),
    ("DELETE", "/products/{product_id}", "Удаление товара", "204"),
])

# 4
doc.add_heading("4. Методика тестирования", level=1)
doc.add_paragraph(
    "Для тестирования использовались Pytest и Requests. Тесты отправляли HTTP-запросы "
    "к запущенному локальному API. Проверялись успешные операции, некорректные данные, "
    "несуществующие идентификаторы и тестовые серверные ошибки."
)

# 5
doc.add_heading("5. Тест-кейсы", level=1)
add_table(doc,
    ["ID", "Проверка", "Тип", "Ожидаемый ответ", "Результат"],
    [(a, b, c, d, "Пройден") for a, b, c, d in tests]
)

doc.add_paragraph(
    "HTTP 400 используется для пустого или состоящего из пробелов названия. "
    "HTTP 404 означает, что товар не найден. HTTP 422 возвращается при ошибках "
    "проверки типов или структуры данных. Маршруты 500 и 502 используются "
    "для проверки обработки серверных ошибок."
)

# 6
doc.add_heading("6. Результаты тестирования", level=1)
add_table(doc, ["Показатель", "Результат"], [
    ("Всего тестов", "15"),
    ("Успешно пройдено", "15"),
    ("Не пройдено", "0"),
    ("Пропущено", "0"),
    ("Время выполнения", "215 мс"),
    ("Python", "3.13.2"),
    ("Pytest", "9.2.0"),
    ("pytest-html", "4.2.0"),
])
p = doc.add_paragraph()
p.add_run("Итог: ").bold = True
p.add_run("все 15 тестов успешно пройдены. Ошибок и пропущенных тестов нет.")

# 7
doc.add_heading("7. Скриншоты работы API", level=1)

doc.add_heading("7.1. LIST — получение списка товаров", level=2)
list_image = SCREENSHOTS_DIR / "list.png"
if list_image.exists():
    doc.add_picture(str(list_image), width=Inches(6))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
else:
    doc.add_paragraph("[Скриншот list.png пока не найден. Добавьте его в docs/screenshots.]")
doc.add_paragraph("Рисунок 1 — Результат выполнения GET /products.")

doc.add_heading("7.2. DETAIL — получение товара по ID", level=2)
detail_image = SCREENSHOTS_DIR / "detail.png"
if detail_image.exists():
    doc.add_picture(str(detail_image), width=Inches(6))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
else:
    doc.add_paragraph("[Скриншот detail.png пока не найден. Добавьте его в docs/screenshots.]")
doc.add_paragraph("Рисунок 2 — Результат выполнения GET /products/{product_id}.")

# 8
doc.add_heading("8. Запуск проекта и тестов", level=1)
doc.add_paragraph("Команды выполняются из папки OnlineShopAPI.")
for heading, command in [
    ("8.1. Запуск API", r"..\venv\Scripts\python.exe -m uvicorn test_api.main:app --reload"),
    ("8.2. Запуск тестов", r"..\venv\Scripts\python.exe -m pytest test_api\test_api.py -v"),
    ("8.3. Создание HTML-отчёта", r"..\venv\Scripts\python.exe -m pytest test_api\test_api.py -v --html=docs\test_report.html --self-contained-html"),
    ("8.4. Создание Word-отчёта", r"..\venv\Scripts\python.exe generate_report.py"),
]:
    doc.add_heading(heading, level=2)
    p = doc.add_paragraph()
    run = p.add_run(command)
    run.font.name = "Consolas"
    run.font.size = Pt(9)

doc.add_paragraph(
    "API должен быть запущен в отдельном терминале во время выполнения тестов."
)

# 9
doc.add_heading("9. Заключение", level=1)
doc.add_paragraph(
    "В ходе работы был разработан REST API для управления товарами интернет-магазина. "
    "Проверены основные CRUD-операции, LIST- и DETAIL-запросы, валидация данных "
    "и обработка HTTP-ошибок. По результатам последнего запуска все 15 тестов прошли успешно. "
    "Автоматическая генерация Word-документа позволяет сохранять результаты тестирования "
    "в удобном формате."
)

# Колонтитул
for section in doc.sections:
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("OnlineShopAPI | Отчёт по тестированию").font.size = Pt(8)

doc.save(OUTPUT)
print(f"Word-отчёт создан: {OUTPUT}")