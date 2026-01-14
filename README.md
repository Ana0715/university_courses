Описание проекта

---

Это Django‑приложение с использованием Django REST Framework (DRF), реализующее API для: управления университетами (University), управления курсами (Course), связывания курсов с университетами в конкретных семестрах (UniversityCourse).

---

Ключевые возможности:

CRUD‑операции для всех моделей.

Вложенные эндпоинты для просмотра курсов университета.

Статистика по курсам (количество, средняя длительность).

Фильтрация, поиск и сортировка данных.

---

Установка и запуск

1. Клонируйте репозиторий
2. Выполните миграции
- python manage.py makemigrations
- python manage.py migrate
3. Создайте суперпользователя (для админ‑панели)
- python manage.py createsuperuser
6. Запустите сервер
- python manage.py runserver

---

Основные ресурсы

1. Universities

GET /api/ucourses/universities/ — список университетов

POST /api/ucourses/universities/ — создать университет

GET /api/ucourses/universities/{id}/ — детали об университете

PUT/PATCH /api/ucourses/universities/{id}/ — обновить

DELETE /api/ucourses/universities/{id}/ — удалить

2. Courses

GET /api/ucourses/courses/ — список курсов

POST /api/ucourses/courses/ — создать курс

GET /api/ucourses/courses/{id}/ — детали о курсе

PUT/PATCH /api/ucourses/courses/{id}/ — обновить

DELETE /api/ucourses/courses/{id}/ — удалить

3. University‑Courses (связи)

GET /api/ucourses/university-courses/ — список связей

POST /api/ucourses/university-courses/ — создать связь

GET /api/ucourses/university-courses/{id}/ — детали

PUT/PATCH /api/ucourses/university-courses/{id}/ — обновить

DELETE /api/ucourses/university-courses/{id}/ — удалить

---

Кастомные эндпоинты

1. Курсы университета - возвращает все курсы, привязанные к университету, с семестром и длительностью.

GET /api/ucourses/universities/{id}/courses/

2. Статистика по курсам

GET /api/ucourses/universities/{id}/course-stats/

3. Фильтрация и поиск
- Поиск по названию:
- - ?search=math (ищет в university.name, course.title)
- Фильтрация по семестру:
- - ?semester__contains=2025
- Сортировка по длительности:
- - ?ordering=duration_weeks (возрастание)
- - ?ordering=-duration_weeks (убывание)

4. Документация API
Доступна через:
- Swagger: http://localhost:8000/swagger/
- ReDoc: http://localhost:8000/redoc/
