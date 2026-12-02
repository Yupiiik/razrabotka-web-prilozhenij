# Лабораторная работа № 1

## Создание виртуального окружения. Контроллеры и маршруты

**Студент:** Кулябцев Богдан
**Группа:** ПИЖ-б-о-25-2
**Преподаватель:** Новикова Елена Николаевна
**Среда разработки:** Visual Studio Code

---

## Цель работы

Настроить виртуальное окружение. Разработать контроллер приложения и организовать маршруты.

---

## Ход работы

### 1. Создание виртуального окружения

Создана папка `MyProject`, открыта в VS Code (`File → Open Folder`). В терминале VS Code (`Ctrl+` ` ``) выполнена команда:

```bash
python -m venv venv
```

В папке `MyProject` появилась папка `venv`.

> 📷 **Рисунок 1** — папка `venv` в проводнике VS Code
>
> ![Рисунок 1](images/fig01_venv_folder.png)

Активация окружения:

```bash
venv\Scripts\activate
```

> Если в PowerShell появилась ошибка политики выполнения скриптов, выполнить:
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
> либо открыть терминал **Command Prompt**.

В начале строки терминала появилось имя окружения `(venv)`.

> 📷 **Рисунок 2** — терминал с активированным окружением `(venv)`
>
> ![Рисунок 2](images/fig02_venv_activated.png)

Для VS Code выбран интерпретатор из окружения: `Ctrl+Shift+P → Python: Select Interpreter → .\venv\Scripts\python.exe`.

> 📷 **Рисунок 3** — выбранный интерпретатор в нижней строке состояния VS Code
>
> ![Рисунок 3](images/fig03_interpreter.png)

Проверка установленных пакетов:

```bash
pip list
```

В чистом окружении установлены только `pip` и `setuptools` (в новых версиях Python — только `pip`).

> 📷 **Рисунок 4** — результат `pip list` до установки Django
>
> ![Рисунок 4](images/fig04_pip_list_before.png)

### 2. Установка Django

```bash
pip install Django
```

> 📷 **Рисунок 5** — установка Django
>
> ![Рисунок 5](images/fig05_pip_install.png)

Повторная проверка:

```bash
pip list
```

В списке появились `Django`, `asgiref`, `sqlparse` (и `tzdata` на Windows).

> 📷 **Рисунок 6** — результат `pip list` после установки Django
>
> ![Рисунок 6](images/fig06_pip_list_after.png)

Получение списка подкоманд:

```bash
django-admin
```

> 📷 **Рисунок 7** — список доступных подкоманд `django-admin`
>
> ![Рисунок 7](images/fig07_django_admin.png)

### 3. Создание проекта

```bash
django-admin startproject MySite
```

Структура проекта: внешняя папка `MySite` с файлом `manage.py` и вложенная одноимённая папка `MySite` — пакет конфигурации (`__init__.py`, `asgi.py`, `settings.py`, `urls.py`, `wsgi.py`).

> 📷 **Рисунок 8** — структура проекта в проводнике VS Code
>
> ![Рисунок 8](images/fig08_project_structure.png)

### 4. Запуск сервера

```bash
cd MySite
python manage.py runserver
```

Сервер запускается по адресу <http://127.0.0.1:8000/>.

> 📷 **Рисунок 9** — вывод `runserver` в терминале
>
> ![Рисунок 9](images/fig09_runserver.png)

> 📷 **Рисунок 10** — стартовая страница Django («The install worked successfully!»)
>
> ![Рисунок 10](images/fig10_welcome_page.png)

После запуска в проекте появился файл базы данных `db.sqlite3` (SQLite используется в Django по умолчанию). Остановка сервера — `Ctrl+C`.

### 5. Создание приложения

Во второй вкладке терминала (с активированным `venv`):

```bash
cd MySite
python manage.py startapp news
```

> 📷 **Рисунок 11** — папка приложения `news` в проекте
>
> ![Рисунок 11](images/fig11_news_app.png)

### 6. Регистрация приложения

В файле `MySite/settings.py` в список `INSTALLED_APPS` добавлена строка:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'news.apps.NewsConfig',
]
```

> 📷 **Рисунок 12** — `INSTALLED_APPS` с зарегистрированным приложением
>
> ![Рисунок 12](images/fig12_installed_apps.png)

### 7. Создание контроллера

В файле `news/views.py`:

```python
from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    print(request)
    return HttpResponse('Hello world')
```

Контроллер `index` принимает объект запроса `request` (данные о запросе, клиенте, браузере, cookies, сессии) и возвращает объект `HttpResponse`.

> 📷 **Рисунок 13** — код контроллера `index` в `views.py`
>
> ![Рисунок 13](images/fig13_views_index.png)

### 8. Маршрутизация

Без настроенного маршрута при переходе на `http://127.0.0.1:8000/news/` Django возвращает ошибку 404 — маршрутизатор не знает такого адреса.

> 📷 **Рисунок 14** — страница ошибки 404 (`Page not found at /news/`)
>
> ![Рисунок 14](images/fig14_404.png)

Маршруты хранятся в `MySite/urls.py`. Изначально там только маршрут админки:

```python
urlpatterns = [
    path('admin/', admin.site.urls),
]
```

> 📷 **Рисунок 15** — страница входа в админку `/admin/`
>
> ![Рисунок 15](images/fig15_admin.png)

Добавлен импорт контроллера и маршрут:

```python
from django.contrib import admin
from django.urls import path
from news.views import index

urlpatterns = [
    path('admin/', admin.site.urls),
    path('news/', index),
]
```

> **Примечание.** В PyCharm для этого требовалось отмечать папку как *Sources Root*. В VS Code это не нужно: сервер запускается из папки с `manage.py`, она автоматически попадает в путь поиска модулей. Если Pylance подчёркивает импорт — выбран не тот интерпретатор (см. рисунок 3).

> 📷 **Рисунок 16** — страница `/news/` с текстом `Hello world`
>
> ![Рисунок 16](images/fig16_news_hello.png)

Для просмотра атрибутов запроса в `index` добавлена строка `print(dir(request))`:

```python
def index(request):
    print(dir(request))
    return HttpResponse('Hello world')
```

> 📷 **Рисунок 17** — вывод `dir(request)` в терминале
>
> ![Рисунок 17](images/fig17_dir_request.png)

### 9. Второй контроллер `test`

```python
def index(request):
    # print(dir(request))
    return HttpResponse('Hello world')


def test(request):
    return HttpResponse('<h1>Тестовая страница</h1>')
```

Маршрут в `MySite/urls.py`:

```python
from news.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('news/', index),
    path('test/', test),
]
```

> 📷 **Рисунок 18** — страница `http://127.0.0.1:8000/test/`
>
> ![Рисунок 18](images/fig18_test_page.png)

### 10. Вынесение маршрутов приложения в `news/urls.py`

Страница `test` должна быть вложенной в приложение `news`. Для этого маршруты приложения вынесены в отдельный файл.

В `MySite/urls.py` подключена функция `include`:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('news/', include('news.urls')),
]
```

В приложении `news` создан файл `urls.py` (ПКМ по папке `news` → *New File* → `urls.py`):

```python
from django.urls import path
from .views import *

urlpatterns = [
    path('', index),
    path('test/', test),
]
```

> 📷 **Рисунок 19** — файлы `MySite/urls.py` и `news/urls.py`
>
> ![Рисунок 19](images/fig19_urls_files.png)

> 📷 **Рисунок 20** — страница `http://127.0.0.1:8000/news/` (`Hello world`)
>
> ![Рисунок 20](images/fig20_news_index.png)

> 📷 **Рисунок 21** — страница `http://127.0.0.1:8000/news/test/` («Тестовая страница»)
>
> ![Рисунок 21](images/fig21_news_test.png)

---

## Вывод

В ходе лабораторной работы было создано и активировано виртуальное окружение, установлен Django, создан проект `MySite` и приложение `news`. Приложение зарегистрировано в `settings.py`. Написаны контроллеры `index` и `test` в файле `views.py`, организована маршрутизация: маршруты приложения вынесены в `news/urls.py` и подключены к проекту с помощью функции `include`. Работоспособность проверена запуском отладочного сервера и переходом по адресам `/news/` и `/news/test/`.
