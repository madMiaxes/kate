import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import db
from app.models import User, Section, Topic, Content, Test, Question

def load_demo_content(app):
    with app.app_context():
        db.create_all()

        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin', email='admin@example.com', role='admin')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print('Admin user created: admin / admin123')

        section1 = Section.query.filter_by(title='Основы баз данных').first()
        if not section1:
            section1 = Section(
                title='Основы баз данных',
                description='Фундаментальные концепции баз данных и систем управления базами данных',
                order_index=1
            )
            db.session.add(section1)
            db.session.commit()

            topics1_data = [
                ('Введение в базы данных', 1),
                ('Модели данных', 2),
                ('Реляционная модель', 3),
            ]
            for title, order in topics1_data:
                topic = Topic(section_id=section1.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics1 = Topic.query.filter_by(section_id=section1.id).order_by(Topic.order_index).all()

            contents1_data = [
                ('<h2>Что такое база данных?</h2><p>База данных — это организованная коллекция структурированных данных, хранимая в электронном виде в компьютерной системе. Базы данных позволяют эффективно хранить, извлекать и управлять данными.</p><p>Современные СУБД (системы управления базами данных) обеспечивают надежное хранение данных, поддержку множества одновременных пользователей, резервное копирование и восстановление.</p>', 1),
                ('<h2>Типы баз данных</h2><ul><li><strong>Реляционные (SQL)</strong> — данные хранятся в виде таблиц с строками и столбцами (MySQL, PostgreSQL, Oracle)</li><li><strong>NoSQL</strong> — неструктурированные данные (MongoDB, Redis, Cassandra)</li><li><strong>Иерархические</strong> — данные в виде дерева (IBM IMS)</li><li><strong>Объектно-ориентированные</strong> — данные как объекты (ObjectDB)</li></ul>', 2),
            ]
            for text, order in contents1_data:
                content = Content(topic_id=topics1[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents2_data = [
                ('<h2>Модели данных</h2><p>Модель данных — это концептуальный инструмент, который описывает структуру данных, отношения между ними и ограничения целостности.</p>', 1),
                ('<h3>Основные типы моделей данных:</h3><ol><li><strong>Концептуальная модель</strong> — высокоуровневое представление бизнес-требований</li><li><strong>Логическая модель</strong> — структура без привязки к конкретной СУБД</li><li><strong>Физическая модель</strong> — детальное описание для конкретной СУБД</li></ol>', 2),
            ]
            for text, order in contents2_data:
                content = Content(topic_id=topics1[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents3_data = [
                ('<h2>Реляционная модель данных</h2><p>Реляционная модель, предложенная Эдгаром Коддом в 1970 году, основана на математической теории множеств и теории отношений.</p>', 1),
                ('<h3>Основные понятия:</h3><ul><li><strong>Отношение (таблица)</strong> — двумерная структура с строками и столбцами</li><li><strong>Атрибут (столбец)</strong> — именованная характеристика отношения</li><li><strong>Кортеж (строка)</strong> — отдельная запись в таблице</li><li><strong>Ключ</strong> — атрибут, уникально идентифицирующий строку</li></ul>', 2),
            ]
            for text, order in contents3_data:
                content = Content(topic_id=topics1[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 1 with {len(topics1)} topics')

        section2 = Section.query.filter_by(title='Администрирование PostgreSQL').first()
        if not section2:
            section2 = Section(
                title='Администрирование PostgreSQL',
                description='Практические аспекты установки, настройки и администрирования PostgreSQL',
                order_index=2
            )
            db.session.add(section2)
            db.session.commit()

            topics2_data = [
                ('Установка и настройка PostgreSQL', 1),
                ('Управление пользователями', 2),
                ('Резервное копирование', 3),
            ]
            for title, order in topics2_data:
                topic = Topic(section_id=section2.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics2 = Topic.query.filter_by(section_id=section2.id).order_by(Topic.order_index).all()

            content4 = Content(
                topic_id=topics2[0].id,
                content_type='text',
                content_text='<h2>Установка PostgreSQL в Windows</h2><p>PostgreSQL можно установить через инсталлятор с официального сайта или через пакетные менеджеры.</p><h3>Системные требования:</h3><ul><li>Windows 10/11 или Windows Server 2016+</li><li>Процессор x86/x64</li><li>Минимум 2 GB RAM</li><li>500 MB свободного места на диске</li></ul>',
                order_index=1
            )
            db.session.add(content4)

            content5 = Content(
                topic_id=topics2[1].id,
                content_type='text',
                content_text='<h2>Управление пользователями в PostgreSQL</h2><p>PostgreSQL предоставляет мощную систему аутентификации и авторизации.</p><h3>Создание пользователя:</h3><pre><code>CREATE USER username WITH PASSWORD \'password\';</code></pre><h3>Выдача прав:</h3><pre><code>GRANT ALL PRIVILEGES ON DATABASE dbname TO username;</code></pre>',
                order_index=1
            )
            db.session.add(content5)

            content6 = Content(
                topic_id=topics2[2].id,
                content_type='text',
                content_text='<h2>Резервное копирование PostgreSQL</h2><p>Регулярное резервное копирование — критически важная задача администратора.</p><h3>pg_dump — создание дампа:</h3><pre><code>pg_dump -U postgres -F c -b -v -f backup.dump dbname</code></pre><h3>Восстановление:</h3><pre><code>pg_restore -U postgres -d dbname -v backup.dump</code></pre>',
                order_index=1
            )
            db.session.add(content6)

            db.session.commit()
            print(f'Created section 2 with {len(topics2)} topics')

        topic_intro = Topic.query.filter_by(title='Введение в базы данных').first()
        if topic_intro:
            test1 = Test.query.filter_by(title='Тест: Основы баз данных').first()
            if not test1:
                test1 = Test(
                    topic_id=topic_intro.id,
                    title='Тест: Основы баз данных',
                    description='Проверка базовых знаний о базах данных',
                    passing_score=70
                )
                db.session.add(test1)
                db.session.commit()

                questions1 = [
                    {'question_type': 'single', 'question_text': 'Что является основной единицей хранения данных в реляционной БД?', 'options': ['Строка', 'Столбец', 'Таблица', 'База данных'], 'correct_answer': 'Таблица', 'order_index': 1},
                    {'question_type': 'single', 'question_text': 'Какой тип баз данных использует SQL?', 'options': ['Реляционные', 'Иерархические', 'Объектные', 'NoSQL'], 'correct_answer': 'Реляционные', 'order_index': 2},
                    {'question_type': 'multiple', 'question_text': 'Выберите типы СУБД (несколько правильных):', 'options': ['MySQL', 'MongoDB', 'Photoshop', 'PostgreSQL'], 'correct_answer': ['MySQL', 'MongoDB', 'PostgreSQL'], 'order_index': 3},
                    {'question_type': 'text', 'question_text': 'Как расшифровывается СУБД?', 'correct_answer': 'система управления базами данных', 'order_index': 4},
                ]
                for q_data in questions1:
                    question = Question(test_id=test1.id)
                    question.question_type = q_data['question_type']
                    question.question_text = q_data['question_text']
                    question.order_index = q_data['order_index']
                    if q_data['question_type'] in ['single', 'multiple']:
                        question.set_options(q_data['options'])
                        question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                    else:
                        question.correct_answer = json.dumps(q_data['correct_answer'])
                    db.session.add(question)
                db.session.commit()
                print('Created test 1: Основы баз данных')

        topic_users = Topic.query.filter_by(title='Управление пользователями').first()
        if topic_users:
            test2 = Test.query.filter_by(title='Тест: Управление пользователями').first()
            if not test2:
                test2 = Test(
                    topic_id=topic_users.id,
                    title='Тест: Управление пользователями',
                    description='Проверка знаний по работе с пользователями PostgreSQL',
                    passing_score=70
                )
                db.session.add(test2)
                db.session.commit()

                questions2 = [
                    {'question_type': 'single', 'question_text': 'Какая команда создаёт пользователя в PostgreSQL?', 'options': ['CREATE USER', 'ADD USER', 'NEW USER', 'CREATE ACCOUNT'], 'correct_answer': 'CREATE USER', 'order_index': 1},
                    {'question_type': 'multiple', 'question_text': 'Какие права можно выдать пользователю?', 'options': ['SELECT', 'INSERT', 'DELETE', 'CREATE DATABASE'], 'correct_answer': ['SELECT', 'INSERT', 'DELETE', 'CREATE DATABASE'], 'order_index': 2},
                    {'question_type': 'text', 'question_text': 'Как называется система прав в PostgreSQL?', 'correct_answer': 'grant', 'order_index': 3},
                ]
                for q_data in questions2:
                    question = Question(test_id=test2.id)
                    question.question_type = q_data['question_type']
                    question.question_text = q_data['question_text']
                    question.order_index = q_data['order_index']
                    if q_data['question_type'] in ['single', 'multiple']:
                        question.set_options(q_data['options'])
                        question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                    else:
                        question.correct_answer = json.dumps(q_data['correct_answer'])
                    db.session.add(question)
                db.session.commit()
                print('Created test 2: Управление пользователями')

        section3 = Section.query.filter_by(title='Python программирование').first()
        if not section3:
            section3 = Section(
                title='Python программирование',
                description='Изучение языка Python от основ до продвинутых концепций',
                order_index=3
            )
            db.session.add(section3)
            db.session.commit()

            topics3_data = [
                ('Синтаксис Python', 1),
                ('Функции и модули', 2),
                ('ООП в Python', 3),
                ('Работа с файлами', 4),
            ]
            for title, order in topics3_data:
                topic = Topic(section_id=section3.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics3 = Topic.query.filter_by(section_id=section3.id).order_by(Topic.order_index).all()

            contents_py1 = [
                ('<h2>Основы синтаксиса Python</h2><p>Python — высокоуровневый интерпретируемый язык программирования с динамической типизацией.</p><h3>Переменные:</h3><pre><code>x = 10\nname = "Python"\nis_active = True</code></pre><h3>Типы данных:</h3><ul><li><strong>int</strong> — целые числа</li><li><strong>float</strong> — числа с плавающей точкой</li><li><strong>str</strong> — строки</li><li><strong>bool</strong> — логические значения</li></ul>', 1),
                ('<h2>Условные операторы</h2><pre><code>if x > 0:\n    print("Положительное")\nelif x < 0:\n    print("Отрицательное")\nelse:\n    print("Ноль")</code></pre><h2>Циклы</h2><pre><code>for i in range(5):\n    print(i)\n\nwhile x > 0:\n    x -= 1</code></pre>', 2),
            ]
            for text, order in contents_py1:
                content = Content(topic_id=topics3[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_py2 = [
                ('<h2>Функции в Python</h2><pre><code>def greet(name):\n    return f"Hello, {name}!"\n\nresult = greet("World")</code></pre><h3>Параметры по умолчанию:</h3><pre><code>def power(base, exponent=2):\n    return base ** exponent</code></pre><h3>*args и **kwargs:</h3><pre><code>def func(*args, **kwargs):\n    print(args, kwargs)</code></pre>', 1),
                ('<h2>Модули и пакеты</h2><p>Модуль — это файл с кодом Python. Пакет — директория с модулями.</p><h3>Импорт модулей:</h3><pre><code>import math\nfrom math import sqrt\nfrom math import sqrt as s</code></pre><h3>Стандартная библиотека:</h3><ul><li><strong>os</strong> — работа с ОС</li><li><strong>sys</strong> — системные функции</li><li><strong>datetime</strong> — дата и время</li><li><strong>json</strong> — JSON</li></ul>', 2),
            ]
            for text, order in contents_py2:
                content = Content(topic_id=topics3[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_py3 = [
                ('<h2>Классы и объекты</h2><pre><code>class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n    \n    def bark(self):\n        return f"{self.name} говорит: Гав!"</code></pre><h3>Создание объекта:</h3><pre><code>dog = Dog("Бобик", 3)\nprint(dog.bark())</code></pre>', 1),
                ('<h2>Наследование</h2><pre><code>class Animal:\n    def __init__(self, name):\n        self.name = name\n\nclass Cat(Animal):\n    def meow(self):\n        return f"{self.name} говорит: Мяу!"</code></pre><h3>Инкапсуляция:</h3><pre><code>class BankAccount:\n    def __init__(self, balance):\n        self.__balance = balance\n    \n    def get_balance(self):\n        return self.__balance</code></pre>', 2),
            ]
            for text, order in contents_py3:
                content = Content(topic_id=topics3[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_py4 = [
                ('<h2>Работа с текстовыми файлами</h2><pre><code>with open("file.txt", "r") as f:\n    content = f.read()\n\nwith open("output.txt", "w") as f:\n    f.write("Hello")</code></pre><h3>Режимы:</h3><ul><li><strong>r</strong> — чтение</li><li><strong>w</strong> — запись</li><li><strong>a</strong> — добавление</li><li><strong>b</strong> — бинарный режим</li></ul>', 1),
                ('<h2>JSON файлы</h2><pre><code>import json\n\ndata = {"name": "John", "age": 30}\n\nwith open("data.json", "w") as f:\n    json.dump(data, f)\n\n\nwith open("data.json", "r") as f:\n    loaded = json.load(f)</code></pre>', 2),
            ]
            for text, order in contents_py4:
                content = Content(topic_id=topics3[3].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 3: Python программирование')

            topic_py_syntax = Topic.query.filter_by(title='Синтаксис Python').first()
            if topic_py_syntax:
                test_py1 = Test.query.filter_by(title='Тест: Синтаксис Python').first()
                if not test_py1:
                    test_py1 = Test(
                        topic_id=topic_py_syntax.id,
                        title='Тест: Синтаксис Python',
                        description='Проверка знаний синтаксиса Python',
                        passing_score=70
                    )
                    db.session.add(test_py1)
                    db.session.commit()

                    questions_py1 = [
                        {'question_type': 'single', 'question_text': 'Какой символ используется для комментария в Python?', 'options': ['//', '#', '--', '/*'], 'correct_answer': '#', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какой тип данных используется для хранения текста?', 'options': ['int', 'float', 'str', 'bool'], 'correct_answer': 'str', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите корректные типы данных в Python:', 'options': ['int', 'float', 'string', 'bool'], 'correct_answer': ['int', 'float', 'bool'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Какое ключевое слово используется для создания условного оператора?', 'correct_answer': 'if', 'order_index': 4},
                    ]
                    for q_data in questions_py1:
                        question = Question(test_id=test_py1.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Синтаксис Python')

        section4 = Section.query.filter_by(title='Веб-разработка').first()
        if not section4:
            section4 = Section(
                title='Веб-разработка',
                description='Основы веб-разработки: HTML, CSS, JavaScript',
                order_index=4
            )
            db.session.add(section4)
            db.session.commit()

            topics4_data = [
                ('HTML основы', 1),
                ('CSS стилизация', 2),
                ('JavaScript basics', 3),
            ]
            for title, order in topics4_data:
                topic = Topic(section_id=section4.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics4 = Topic.query.filter_by(section_id=section4.id).order_by(Topic.order_index).all()

            contents_web1 = [
                ('<h2>Введение в HTML</h2><p>HTML (HyperText Markup Language) — язык разметки гипертекста для создания веб-страниц.</p><h3>Базовая структура:</h3><pre><code><!DOCTYPE html>\n<html>\n<head>\n    <title>Моя страница</title>\n</head>\n<body>\n    <h1>Привет, мир!</h1>\n</body>\n</html></code></pre>', 1),
                ('<h2>Теги HTML</h2><ul><li><strong><div></strong> — блочный элемент</li><li><strong><span></strong> — строчный элемент</li><li><strong><a href=""></strong> — ссылка</li><li><strong><img src=""></strong> — изображение</li><li><strong><ul>, <ol></strong> — списки</li><li><strong><table></strong> — таблица</li></ul>', 2),
            ]
            for text, order in contents_web1:
                content = Content(topic_id=topics4[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_web2 = [
                ('<h2>CSS селекторы</h2><pre><code>/* Селектор по тегу */\np { color: blue; }\n\n/* Селектор по классу */\n.title { font-size: 24px; }\n\n/* Селектор по ID */\n#header { background: gray; }</code></pre><h3>Приоритет:</h3><ol><li>!important</li><li>inline styles</li><li>ID селекторы</li><li>Классы, атрибуты</li><li>Теги</li></ol>', 1),
                ('<h2>Flexbox и Grid</h2><pre><code>.container {\n    display: flex;\n    justify-content: space-between;\n}\n\n.grid {\n    display: grid;\n    grid-template-columns: 1fr 1fr 1fr;\n}</code></pre>', 2),
            ]
            for text, order in contents_web2:
                content = Content(topic_id=topics4[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_web3 = [
                ('<h2>Переменные и типы данных</h2><pre><code>let name = "John";\nconst age = 25;\nlet isActive = true;\nlet score = 95.5;</code></pre><h3>Операторы:</h3><ul><li><strong>===</strong> — строгое равенство</li><li><strong>!==</strong> — строгое неравенство</li><li><strong>&&</strong> — логическое И</li><li><strong>||</strong> — логическое ИЛИ</li></ul>', 1),
                ('<h2>Функции</h2><pre><code>function greet(name) {\n    return "Hello, " + name;\n}\n\nconst add = (a, b) => a + b;\n\nconsole.log(greet("World"));</code></pre>', 2),
            ]
            for text, order in contents_web3:
                content = Content(topic_id=topics4[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 4: Веб-разработка')

            topic_html = Topic.query.filter_by(title='HTML основы').first()
            if topic_html:
                test_html = Test.query.filter_by(title='Тест: HTML основы').first()
                if not test_html:
                    test_html = Test(
                        topic_id=topic_html.id,
                        title='Тест: HTML основы',
                        description='Проверка знаний HTML',
                        passing_score=70
                    )
                    db.session.add(test_html)
                    db.session.commit()

                    questions_html = [
                        {'question_type': 'single', 'question_text': 'Какой тег используется для создания ссылки?', 'options': ['<link>', '<a>', '<href>', '<url>'], 'correct_answer': '<a>', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какой тег создаёт нумерованный список?', 'options': ['<ul>', '<li>', '<ol>', '<dl>'], 'correct_answer': '<ol>', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите блочные элементы:', 'options': ['<div>', '<span>', '<p>', '<h1>'], 'correct_answer': ['<div>', '<p>', '<h1>'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Какой атрибут тега img указывает путь к изображению?', 'correct_answer': 'src', 'order_index': 4},
                    ]
                    for q_data in questions_html:
                        question = Question(test_id=test_html.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: HTML основы')

        section5 = Section.query.filter_by(title='Администрирование Linux').first()
        if not section5:
            section5 = Section(
                title='Администрирование Linux',
                description='Настройка и управление операционной системой Linux',
                order_index=5
            )
            db.session.add(section5)
            db.session.commit()

            topics5_data = [
                ('Основы командной строки', 1),
                ('Управление пользователями', 2),
                ('Сетевые настройки', 3),
            ]
            for title, order in topics5_data:
                topic = Topic(section_id=section5.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics5 = Topic.query.filter_by(section_id=section5.id).order_by(Topic.order_index).all()

            contents_linux1 = [
                ('<h2>Базовые команды Linux</h2><pre><code>ls -la          # список файлов\ncd /path        # смена директории\npwd             # текущий путь\nmkdir dir       # создать папку\nrm -rf dir      # удалить папку</code></pre><h3>Навигация:</h3><ul><li><strong>~</strong> — домашняя директория</li><li><strong>.</strong> — текущая директория</li><li><strong>..</strong> — родительская директория</li></ul>', 1),
                ('<h2>Работа с файлами</h2><pre><code>cat file.txt        # просмотр файла\nhead -n 10 file  # первые 10 строк\ntail -n 10 file  # последние 10 строк\ngrep "text" file # поиск текста\nchmod 755 file   # права доступа</code></pre>', 2),
            ]
            for text, order in contents_linux1:
                content = Content(topic_id=topics5[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_linux2 = [
                ('<h2>Управление пользователями</h2><pre><code>useradd username     # создать пользователя\nuserdel username     # удалить пользователя\npasswd username       # изменить пароль\nusermod -aG group user  # добавить в группу</code></pre><h3>Группы:</h3><pre><code>groups username      # список групп\ngroupadd groupname   # создать группу</code></pre>', 1),
                ('<h2>sudo и права root</h2><p>sudo позволяет выполнять команды от имени суперпользователя.</p><pre><code>sudo apt update\nsudo systemctl restart nginx</code></pre><h3>Файл /etc/sudoers:</h3><pre><code>username ALL=(ALL) ALL</code></pre>', 2),
            ]
            for text, order in contents_linux2:
                content = Content(topic_id=topics5[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_linux3 = [
                ('<h2>Настройка сети</h2><pre><code>ip addr show        # показать IP адреса\nip route show       # таблица маршрутизации\nnetstat -tulpn      # открытые порты\nss -tulpn           # альтернатива netstat</code></pre>', 1),
                ('<h2>firewalld и iptables</h2><pre><code>firewall-cmd --list-all\nfirewall-cmd --add-port=80/tcp\nfirewall-cmd --permanent --add-port=80/tcp</code></pre><h3>Проверка соединения:</h3><pre><code>ping 8.8.8.8\ncurl http://example.com\nwget example.com/file</code></pre>', 2),
            ]
            for text, order in contents_linux3:
                content = Content(topic_id=topics5[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 5: Администрирование Linux')

            topic_linux_cmd = Topic.query.filter_by(title='Основы командной строки').first()
            if topic_linux_cmd:
                test_linux = Test.query.filter_by(title='Тест: Основы Linux').first()
                if not test_linux:
                    test_linux = Test(
                        topic_id=topic_linux_cmd.id,
                        title='Тест: Основы Linux',
                        description='Проверка знаний базовых команд Linux',
                        passing_score=70
                    )
                    db.session.add(test_linux)
                    db.session.commit()

                    questions_linux = [
                        {'question_type': 'single', 'question_text': 'Какая команда показывает текущую директорию?', 'options': ['ls', 'pwd', 'cd', 'dir'], 'correct_answer': 'pwd', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какая команда создаёт директорию?', 'options': ['mkdir', 'mkfile', 'newdir', 'createdir'], 'correct_answer': 'mkdir', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите команды для работы с файлами:', 'options': ['cat', 'rm', 'mkdir', 'chmod'], 'correct_answer': ['cat', 'rm', 'chmod'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Какой символ обозначает домашнюю директорию?', 'correct_answer': '~', 'order_index': 4},
                    ]
                    for q_data in questions_linux:
                        question = Question(test_id=test_linux.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Основы Linux')

        section6 = Section.query.filter_by(title='Компьютерные сети').first()
        if not section6:
            section6 = Section(
                title='Компьютерные сети',
                description='Основы сетевых технологий и протоколов',
                order_index=6
            )
            db.session.add(section6)
            db.session.commit()

            topics6_data = [
                ('Модель OSI', 1),
                ('Протоколы TCP/IP', 2),
                ('IP адресация', 3),
            ]
            for title, order in topics6_data:
                topic = Topic(section_id=section6.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics6 = Topic.query.filter_by(section_id=section6.id).order_by(Topic.order_index).all()

            contents_net1 = [
                ('<h2>Модель OSI</h2><p>OSI (Open Systems Interconnection) — 7-уровневая модель сетевого взаимодействия.</p><ol><li><strong>Физический</strong> — передача битов</li><li><strong>Канальный</strong> — MAC адреса</li><li><strong>Сетевой</strong> — IP адреса</li><li><strong>Транспортный</strong> — TCP/UDP</li><li><strong>Сеансовый</strong> — сессии</li><li><strong>Представления</strong> — кодирование</li><li><strong>Прикладной</strong> — HTTP, FTP</li></ol>', 1),
                ('<h2>Сравнение OSI и TCP/IP</h2><table border="1"><tr><th>OSI</th><th>TCP/IP</th></tr><tr><td>Прикладной</td><td rowspan="3">Прикладной</td></tr><tr><td>Представления</td></tr><tr><td>Сеансовый</td></tr><tr><td>Транспортный</td><td>Транспортный</td></tr><tr><td>Сетевой</td><td>Межсетевой</td></tr><tr><td>Канальный</td><td rowspan="2">Сетевой интерфейс</td></tr><tr><td>Физический</td></tr></table>', 2),
            ]
            for text, order in contents_net1:
                content = Content(topic_id=topics6[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_net2 = [
                ('<h2>TCP протокол</h2><p>Transmission Control Protocol — протокол с установлением соединения.</p><h3>Характеристики:</h3><ul><li>Гарантированная доставка</li><li>Упорядочивание пакетов</li><li>Контроль потока</li><li>Контроль перегрузки</li></ul><h3>Порт:</h3><ul><li>80 — HTTP</li><li>443 — HTTPS</li><li>22 — SSH</li><li>21 — FTP</li></ul>', 1),
                ('<h2>UDP протокол</h2><p>User Datagram Protocol — протокол без установления соединения.</p><h3>Преимущества:</h3><ul><li>Быстрая передача</li><li>Низкая задержка</li><li>Минимальный оверхед</li></ul><h3>Применение:</h3><ul><li>DNS</li><li>VoIP</li><li>Видео стриминг</li><li>DHCP</li></ul>', 2),
            ]
            for text, order in contents_net2:
                content = Content(topic_id=topics6[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_net3 = [
                ('<h2>IPv4 адресация</h2><p>IPv4 адрес состоит из 4 октетов: 192.168.1.1</p><h3>Классы сетей:</h3><ul><li><strong>A</strong> — 1-126 (255.0.0.0)</li><li><strong>B</strong> — 128-191 (255.255.0.0)</li><li><strong>C</strong> — 192-223 (255.255.255.0)</li><li><strong>D</strong> — Multicast</li><li><strong>E</strong> — Reserved</li></ul><h3>Частные адреса:</h3><ul><li>10.0.0.0/8</li><li>172.16.0.0/12</li><li>192.168.0.0/16</li></ul>', 1),
                ('<h2>Подсети и маски</h2><p>Маска подсети определяет границу сети.</p><pre><code>192.168.1.0/24\nМаска: 255.255.255.0\nХостов: 254</code></pre><h3>Расчёт:</h3><pre><code>IP: 192.168.1.100\nMask: 255.255.255.0\nNetwork: 192.168.1.0\nBroadcast: 192.168.1.255</code></pre>', 2),
            ]
            for text, order in contents_net3:
                content = Content(topic_id=topics6[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 6: Компьютерные сети')

            topic_osi = Topic.query.filter_by(title='Модель OSI').first()
            if topic_osi:
                test_osi = Test.query.filter_by(title='Тест: Модель OSI').first()
                if not test_osi:
                    test_osi = Test(
                        topic_id=topic_osi.id,
                        title='Тест: Модель OSI',
                        description='Проверка знаний модели OSI',
                        passing_score=70
                    )
                    db.session.add(test_osi)
                    db.session.commit()

                    questions_osi = [
                        {'question_type': 'single', 'question_text': 'На каком уровне OSI работает HTTP?', 'options': ['Физический', 'Сетевой', 'Прикладной', 'Транспортный'], 'correct_answer': 'Прикладной', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какой протокол обеспечивает гарантированную доставку?', 'options': ['UDP', 'TCP', 'IP', 'ICMP'], 'correct_answer': 'TCP', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите протоколы транспортного уровня:', 'options': ['TCP', 'UDP', 'IP', 'HTTP'], 'correct_answer': ['TCP', 'UDP'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Сколько уровней в модели OSI?', 'correct_answer': '7', 'order_index': 4},
                    ]
                    for q_data in questions_osi:
                        question = Question(test_id=test_osi.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Модель OSI')

        section7 = Section.query.filter_by(title='Алгоритмы и структуры данных').first()
        if not section7:
            section7 = Section(
                title='Алгоритмы и структуры данных',
                description='Базовые алгоритмы и структуры данных для программистов',
                order_index=7
            )
            db.session.add(section7)
            db.session.commit()

            topics7_data = [
                ('Сортировки', 1),
                ('Структуры данных', 2),
                ('Алгоритмическая сложность', 3),
            ]
            for title, order in topics7_data:
                topic = Topic(section_id=section7.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics7 = Topic.query.filter_by(section_id=section7.id).order_by(Topic.order_index).all()

            contents_algo1 = [
                ('<h2>Пузырьковая сортировка</h2><p>Простой алгоритм, который многократно проходит по массиву, меняя местами соседние элементы.</p><pre><code>def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(0, n-i-1):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr</code></pre><h3>Сложность: O(n²)</h3>', 1),
                ('<h2>Быстрая сортировка (QuickSort)</h2><p>Алгоритм разделяй и властвуй, использующий опорный элемент.</p><pre><code>def quicksort(arr):\n    if len(arr) <= 1:\n        return arr\n    pivot = arr[len(arr) // 2]\n    left = [x for x in arr if x < pivot]\n    middle = [x for x in arr if x == pivot]\n    right = [x for x in arr if x > pivot]\n    return quicksort(left) + middle + quicksort(right)</code></pre><h3>Сложность: O(n log n) в среднем</h3>', 2),
            ]
            for text, order in contents_algo1:
                content = Content(topic_id=topics7[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_algo2 = [
                ('<h2>Массив (Array)</h2><p>Последовательная коллекция элементов с доступом по индексу за O(1).</p><h3>Операции:</h3><ul><li>Доступ по индексу — O(1)</li><li>Вставка в конец — O(1) амортизированно</li><li>Поиск — O(n)</li><li>Удаление — O(n)</li></ul>', 1),
                ('<h2>Связный список (Linked List)</h2><p>Коллекция узлов, где каждый узел содержит данные и ссылку на следующий.</p><pre><code>class Node:\n    def __init__(self, data):\n        self.data = data\n        self.next = None\n\nclass LinkedList:\n    def __init__(self):\n        self.head = None</code></pre><h3>Операции:</h3><ul><li>Вставка в начало — O(1)</li><li>Поиск — O(n)</li></ul>', 2),
                ('<h2>Стек и очередь</h2><p><strong>Стек (Stack)</strong> — LIFO (Last In First Out)</p><pre><code>stack = []\nstack.append(1)  # push\nstack.pop()       # pop</code></pre><p><strong>Очередь (Queue)</strong> — FIFO (First In First Out)</p><pre><code>from collections import deque\nqueue = deque()\nqueue.append(1)    # enqueue\nqueue.popleft()   # dequeue</code></pre>', 3),
            ]
            for text, order in contents_algo2:
                content = Content(topic_id=topics7[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_algo3 = [
                ('<h2>Нотация Big O</h2><p>Обозначает верхнюю границу времени выполнения алгоритма.</p><h3>Основные сложности:</h3><ul><li><strong>O(1)</strong> — константное</li><li><strong>O(log n)</strong> — логарифмическое</li><li><strong>O(n)</strong> — линейное</li><li><strong>O(n log n)</strong> — линейно-логарифмическое</li><li><strong>O(n²)</strong> — квадратичное</li><li><strong>O(2ⁿ)</strong> — экспоненциальное</li></ul>', 1),
                ('<h2>Анализ алгоритмов</h2><p>При выборе алгоритма учитывайте:</p><ul><li>Временную сложность</li><li>Пространственную сложность</li><li>Размер входных данных</li><li>Частоту использования</li></ul><h3>Примеры:</h3><table border="1"><tr><th>Size</th><th>O(n)</th><th>O(n²)</th></tr><tr><td>100</td><td>100</td><td>10000</td></tr><tr><td>1000</td><td>1000</td><td>1000000</td></tr></table>', 2),
            ]
            for text, order in contents_algo3:
                content = Content(topic_id=topics7[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 7: Алгоритмы и структуры данных')

            topic_sort = Topic.query.filter_by(title='Сортировки').first()
            if topic_sort:
                test_sort = Test.query.filter_by(title='Тест: Сортировки').first()
                if not test_sort:
                    test_sort = Test(
                        topic_id=topic_sort.id,
                        title='Тест: Сортировки',
                        description='Проверка знаний алгоритмов сортировки',
                        passing_score=70
                    )
                    db.session.add(test_sort)
                    db.session.commit()

                    questions_sort = [
                        {'question_type': 'single', 'question_text': 'Какова сложность пузырьковой сортировки?', 'options': ['O(n)', 'O(log n)', 'O(n²)', 'O(1)'], 'correct_answer': 'O(n²)', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какой алгоритм использует подход "разделяй и властвуй"?', 'options': ['Пузырьковая', 'Быстрая сортировка', 'Линейный поиск', 'Вставка в массив'], 'correct_answer': 'Быстрая сортировка', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите алгоритмы со сложностью O(n log n):', 'options': ['QuickSort', 'MergeSort', 'BubbleSort', 'HeapSort'], 'correct_answer': ['QuickSort', 'MergeSort', 'HeapSort'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Какова сложность поиска элемента в несортированном массиве?', 'correct_answer': 'O(n)', 'order_index': 4},
                    ]
                    for q_data in questions_sort:
                        question = Question(test_id=test_sort.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Сортировки')

        section8 = Section.query.filter_by(title='Английский для IT').first()
        if not section8:
            section8 = Section(
                title='Английский для IT',
                description='Профессиональный английский для IT-специалистов',
                order_index=8
            )
            db.session.add(section8)
            db.session.commit()

            topics8_data = [
                ('IT словарь', 1),
                ('Техническая документация', 2),
                ('Деловая переписка', 3),
            ]
            for title, order in topics8_data:
                topic = Topic(section_id=section8.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics8 = Topic.query.filter_by(section_id=section8.id).order_by(Topic.order_index).all()

            contents_en1 = [
                ('<h2>Basic IT Terms</h2><ul><li><strong>Software</strong> — программное обеспечение</li><li><strong>Hardware</strong> — аппаратное обеспечение</li><li><strong>Network</strong> — сеть</li><li><strong>Database</strong> — база данных</li><li><strong>Server</strong> — сервер</li><li><strong>Client</strong> — клиент</li></ul><h2>Development Terms</h2><ul><li><strong>Bug</strong> — ошибка в программе</li><li><strong>Feature</strong> — функция, возможность</li><li><strong>Release</strong> — выпуск версии</li><li><strong>Deploy</strong> — развёртывание</li></ul>', 1),
                ('<h2>Programming Vocabulary</h2><ul><li><strong>Function</strong> — функция</li><li><strong>Variable</strong> — переменная</li><li><strong>Array</strong> — массив</li><li><strong>Loop</strong> — цикл</li><li><strong>Condition</strong> — условие</li><li><strong>Class</strong> — класс</li><li><strong>Object</strong> — объект</li><li><strong>Method</strong> — метод</li></ul>', 2),
            ]
            for text, order in contents_en1:
                content = Content(topic_id=topics8[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_en2 = [
                ('<h2>Reading Technical Docs</h2><p>Technical documentation often uses:</p><ul><li><strong>Imperative mood</strong> — "Configure the settings"</li><li><strong>Passive voice</strong> — "The file is created"</li><li><strong>Technical terms</strong> — specific vocabulary</li></ul><h3>Common phrases:</h3><ul><li>"The system requires..."</li><li>"It is recommended to..."</li><li>"In case of error..."</li><li>"For more information, see..."</li></ul>', 1),
                ('<h2>Writing Documentation</h2><pre><code>Title: Installation Guide\n\nPrerequisites:\n- Python 3.8+\n- 4GB RAM\n\nSteps:\n1. Download the installer\n2. Run the setup\n3. Configure the environment</code></pre><h3>Tips:</h3><ul><li>Use clear headings</li><li>Number the steps</li><li>Include examples</li><li>Add screenshots</li></ul>', 2),
            ]
            for text, order in contents_en2:
                content = Content(topic_id=topics8[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_en3 = [
                ('<h2>Email Phrases</h2><h3>Starting:</h3><ul><li>"I hope this email finds you well"</li><li>"Thank you for your email"</li><li>"Regarding your request..."</li></ul><h3>Requesting:</h3><ul><li>"Could you please..."</li><li>"I would appreciate if you could..."</li><li>"Would it be possible to..."</li></ul><h3>Ending:</h3><ul><li>"Looking forward to hearing from you"</li><li>"Best regards"</li><li>"Kind regards"</li></ul>', 1),
                ('<h2>Meeting Vocabulary</h2><ul><li><strong>Agenda</strong> — повестка дня</li><li><strong>Minutes</strong> — протокол</li><li><strong>Follow-up</strong> — последующие действия</li><li><strong>Deadline</strong> — срок</li><li><strong>Milestone</strong> — этап</li></ul><h3>Useful expressions:</h3><ul><li>"Let\'s move on to the next topic"</li><li>"Could you elaborate on that?"</li><li>"I suggest we..."</li><li>"To sum up..."</li></ul>', 2),
            ]
            for text, order in contents_en3:
                content = Content(topic_id=topics8[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 8: Английский для IT')

            topic_it_words = Topic.query.filter_by(title='IT словарь').first()
            if topic_it_words:
                test_en = Test.query.filter_by(title='Тест: IT словарь').first()
                if not test_en:
                    test_en = Test(
                        topic_id=topic_it_words.id,
                        title='Тест: IT словарь',
                        description='Проверка знаний IT-терминов на английском',
                        passing_score=70
                    )
                    db.session.add(test_en)
                    db.session.commit()

                    questions_en = [
                        {'question_type': 'single', 'question_text': 'What does "Bug" mean in IT?', 'options': ['Программа', 'Ошибка в коде', 'Сервер', 'База данных'], 'correct_answer': 'Ошибка в коде', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'What is "Deploy"?', 'options': ['Удалить', 'Развернуть', 'Создать', 'Найти'], 'correct_answer': 'Развернуть', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Select programming terms:', 'options': ['Variable', 'Bug', 'Server', 'Function'], 'correct_answer': ['Variable', 'Function'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'What English word means "аппаратное обеспечение"?', 'correct_answer': 'Hardware', 'order_index': 4},
                    ]
                    for q_data in questions_en:
                        question = Question(test_id=test_en.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: IT словарь')

        section9 = Section.query.filter_by(title='DevOps').first()
        if not section9:
            section9 = Section(
                title='DevOps',
                description='Основы DevOps: Docker, CI/CD и автоматизация',
                order_index=9
            )
            db.session.add(section9)
            db.session.commit()

            topics9_data = [
                ('Введение в Docker', 1),
                ('Основы CI/CD', 2),
                ('Kubernetes', 3),
            ]
            for title, order in topics9_data:
                topic = Topic(section_id=section9.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics9 = Topic.query.filter_by(section_id=section9.id).order_by(Topic.order_index).all()

            contents_devops1 = [
                ('<h2>Что такое Docker?</h2><p>Docker — платформа для контейнеризации приложений. Контейнеры изолируют приложения и их зависимости.</p><h3>Основные понятия:</h3><ul><li><strong>Image</strong> — шаблон для создания контейнера</li><li><strong>Container</strong> — запущенный экземпляр образа</li><li><strong>Dockerfile</strong> — инструкция для сборки образа</li><li><strong>Registry</strong> — хранилище образов</li></ul><h3>Базовая команда:</h3><pre><code>docker run hello-world</code></pre>', 1),
                ('<h2>Основные команды Docker</h2><pre><code>docker build -t myapp .       # собрать образ\ndocker images                    # список образов\ndocker run -p 8080:80 myapp    # запустить контейнер\ndocker ps                        # запущенные контейнеры\ndocker stop container_id        # остановить\ndocker rm container_id          # удалить</code></pre><h3>Dockerfile пример:</h3><pre><code>FROM python:3.11\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . .\nCMD ["python", "app.py"]</code></pre>', 2),
            ]
            for text, order in contents_devops1:
                content = Content(topic_id=topics9[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_devops2 = [
                ('<h2>CI/CD пайплайны</h2><p>CI/CD — непрерывная интеграция и доставка. Автоматизирует сборку, тестирование и деплой.</p><h3>Этапы CI/CD:</h3><ol><li><strong>Source</strong> — код в репозитории</li><li><strong>Build</strong> — компиляция/сборка</li><li><strong>Test</strong> — автоматические тесты</li><li><strong>Deploy</strong> — развёртывание</li></ol><h3>Популярные инструменты:</h3><ul><li>Jenkins</li><li>GitLab CI</li><li>GitHub Actions</li><li>CircleCI</li></ul>', 1),
                ('<h2>GitHub Actions</h2><pre><code>name: CI Pipeline\non: [push, pull_request]\njobs:\n  build:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v3\n      - name: Setup Python\n        uses: actions/setup-python@v4\n        with:\n          python-version: 3.11\n      - name: Install dependencies\n        run: pip install -r requirements.txt\n      - name: Run tests\n        run: pytest</code></pre>', 2),
            ]
            for text, order in contents_devops2:
                content = Content(topic_id=topics9[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_devops3 = [
                ('<h2>Kubernetes</h2><p>Kubernetes (K8s) — система оркестрации контейнеров.</p><h3>Основные объекты:</h3><ul><li><strong>Pod</strong> — минимальная единица</li><li><strong>Deployment</strong> — управление подами</li><li><strong>Service</strong> — сетевой доступ</li><li><strong>Ingress</strong> — маршрутизация HTTP</li><li><strong>ConfigMap</strong> — конфигурация</li></ul><h3>kubectl команды:</h3><pre><code>kubectl get pods\nkubectl apply -f deployment.yaml\nkubectl describe pod name\nkubectl logs pod_name</code></pre>', 1),
                ('<h2>Пример Deployment</h2><pre><code>apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: myapp\nspec:\n  replicas: 3\n  selector:\n    matchLabels:\n      app: myapp\n  template:\n    metadata:\n      labels:\n        app: myapp\n    spec:\n      containers:\n      - name: myapp\n        image: myapp:latest\n        ports:\n        - containerPort: 80</code></pre>', 2),
            ]
            for text, order in contents_devops3:
                content = Content(topic_id=topics9[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 9: DevOps')

            topic_docker = Topic.query.filter_by(title='Введение в Docker').first()
            if topic_docker:
                test_devops = Test.query.filter_by(title='Тест: Docker').first()
                if not test_devops:
                    test_devops = Test(
                        topic_id=topic_docker.id,
                        title='Тест: Docker',
                        description='Проверка знаний Docker',
                        passing_score=70
                    )
                    db.session.add(test_devops)
                    db.session.commit()

                    questions_devops = [
                        {'question_type': 'single', 'question_text': 'Что является шаблоном для создания контейнера в Docker?', 'options': ['Container', 'Image', 'Volume', 'Network'], 'correct_answer': 'Image', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какая команда показывает запущенные контейнеры?', 'options': ['docker images', 'docker ps', 'docker run', 'docker stop'], 'correct_answer': 'docker ps', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите инструменты CI/CD:', 'options': ['Jenkins', 'Docker', 'GitLab CI', 'GitHub Actions'], 'correct_answer': ['Jenkins', 'GitLab CI', 'GitHub Actions'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Как называется файл с инструкциями для сборки образа?', 'correct_answer': 'Dockerfile', 'order_index': 4},
                    ]
                    for q_data in questions_devops:
                        question = Question(test_id=test_devops.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Docker')

        section10 = Section.query.filter_by(title='Data Science').first()
        if not section10:
            section10 = Section(
                title='Data Science',
                description='Анализ данных и машинное обучение',
                order_index=10
            )
            db.session.add(section10)
            db.session.commit()

            topics10_data = [
                ('Python для анализа данных', 1),
                ('Визуализация данных', 2),
                ('Основы машинного обучения', 3),
            ]
            for title, order in topics10_data:
                topic = Topic(section_id=section10.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics10 = Topic.query.filter_by(section_id=section10.id).order_by(Topic.order_index).all()

            contents_ds1 = [
                ('<h2>NumPy</h2><p>NumPy — библиотека для работы с многомерными массивами.</p><pre><code>import numpy as np\n\na = np.array([1, 2, 3, 4, 5])\nprint(a.shape)  # (5,)\nprint(a.mean())  # 3.0\n\nb = a.reshape(1, 5)\nprint(b.shape)  # (1, 5)</code></pre><h3>Операции:</h3><ul><li><strong>np.mean()</strong> — среднее</li><li><strong>np.sum()</strong> — сумма</li><li><strong>np.std()</strong> — стандартное отклонение</li></ul>', 1),
                ('<h2>Pandas</h2><p>Pandas — библиотека для анализа табличных данных.</p><pre><code>import pandas as pd\n\ndf = pd.DataFrame({\n    "name": ["Alice", "Bob", "Charlie"],\n    "age": [25, 30, 35],\n    "score": [85, 92, 78]\n})\n\nprint(df.head())\nprint(df.describe())\nprint(df[df["age"] > 25])</code></pre><h3>Основные функции:</h3><ul><li><strong>head()</strong> — первые строки</li><li><strong>describe()</strong> — статистика</li><li><strong>groupby()</strong> — группировка</li><li><strong>merge()</strong> — объединение</li></ul>', 2),
            ]
            for text, order in contents_ds1:
                content = Content(topic_id=topics10[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_ds2 = [
                ('<h2>Matplotlib</h2><pre><code>import matplotlib.pyplot as plt\nimport numpy as np\n\nx = np.linspace(0, 10, 100)\ny = np.sin(x)\n\nplt.figure(figsize=(10, 6))\nplt.plot(x, y, label="sin(x)")\nplt.xlabel("X")\nplt.ylabel("Y")\nplt.title("График синуса")\nplt.legend()\nplt.grid()\nplt.show()</code></pre><h3>Типы графиков:</h3><ul><li><strong>plot()</strong> — линейный</li><li><strong>scatter()</strong> — точечный</li><li><strong>bar()</strong> — столбчатый</li><li><strong>hist()</strong> — гистограмма</li></ul>', 1),
                ('<h2>Seaborn</h2><pre><code>import seaborn as sns\nimport pandas as pd\n\ndf = pd.DataFrame({\n    "x": [1, 2, 3, 4, 5],\n    "y": [2, 4, 5, 4, 5],\n    "category": ["A", "A", "B", "B", "B"]\n})\n\nsns.scatterplot(data=df, x="x", y="y", hue="category")\nsns.lineplot(data=df, x="x", y="y")</code></pre>', 2),
            ]
            for text, order in contents_ds2:
                content = Content(topic_id=topics10[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_ds3 = [
                ('<h2>Что такое Machine Learning?</h2><p>Машинное обучение — подраздел ИИ, где алгоритмы обучаются на данных.</p><h3>Типы обучения:</h3><ul><li><strong>Supervised (с учителем)</strong> — есть размеченные данные</li><li><strong>Unsupervised (без учителя)</strong> — кластеризация, ассоциации</li><li><strong>Reinforcement</strong> — обучение с подкреплением</li></ul><h3>Примеры задач:</h3><ul><li>Классификация (classification)</li><li>Регрессия (regression)</li><li>Кластеризация (clustering)</li></ul>', 1),
                ('<h2>Scikit-learn</h2><pre><code>from sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_squared_error\n\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)\n\nmodel = LinearRegression()\nmodel.fit(X_train, y_train)\n\npredictions = model.predict(X_test)\nerror = mean_squared_error(y_test, predictions)</code></pre><h3>Алгоритмы:</h3><ul><li>LinearRegression</li><li>DecisionTree</li><li>RandomForest</li><li>SVM</li><li>K-Means</li></ul>', 2),
            ]
            for text, order in contents_ds3:
                content = Content(topic_id=topics10[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 10: Data Science')

            topic_numpy = Topic.query.filter_by(title='Python для анализа данных').first()
            if topic_numpy:
                test_ds = Test.query.filter_by(title='Тест: Анализ данных').first()
                if not test_ds:
                    test_ds = Test(
                        topic_id=topic_numpy.id,
                        title='Тест: Анализ данных',
                        description='Проверка знаний анализа данных',
                        passing_score=70
                    )
                    db.session.add(test_ds)
                    db.session.commit()

                    questions_ds = [
                        {'question_type': 'single', 'question_text': 'Какая библиотека используется для работы с многомерными массивами?', 'options': ['Pandas', 'NumPy', 'Matplotlib', 'Scikit-learn'], 'correct_answer': 'NumPy', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какой метод Pandas показывает статистику DataFrame?', 'options': ['head()', 'describe()', 'groupby()', 'merge()'], 'correct_answer': 'describe()', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите типы машинного обучения:', 'options': ['Supervised', 'Unsupervised', 'Reinforcement', 'Compiled'], 'correct_answer': ['Supervised', 'Unsupervised', 'Reinforcement'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Какая функция Scikit-learn разделяет данные на train/test?', 'correct_answer': 'train_test_split', 'order_index': 4},
                    ]
                    for q_data in questions_ds:
                        question = Question(test_id=test_ds.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Анализ данных')

        section11 = Section.query.filter_by(title='Информационная безопасность').first()
        if not section11:
            section11 = Section(
                title='Информационная безопасность',
                description='Основы информационной безопасности и защиты данных',
                order_index=11
            )
            db.session.add(section11)
            db.session.commit()

            topics11_data = [
                ('Основы криптографии', 1),
                ('Аутентификация и авторизация', 2),
                ('Защита сетей', 3),
            ]
            for title, order in topics11_data:
                topic = Topic(section_id=section11.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics11 = Topic.query.filter_by(section_id=section11.id).order_by(Topic.order_index).all()

            contents_sec1 = [
                ('<h2>Симметричное шифрование</h2><p>Симметричное шифрование использует один ключ для шифрования и расшифрования.</p><h3>Популярные алгоритмы:</h3><ul><li><strong>AES</strong> — Advanced Encryption Standard</li><li><strong>DES</strong> — устаревший стандарт</li><li><strong>3DES</strong> — тройной DES</li><li><strong>ChaCha20</strong> — современный потоковый шифр</li></ul><h3>Принцип:</h3><pre><code>зашифрованный = encrypt(открытый_текст, ключ)\nоткрытый_текст = decrypt(зашифрованный, ключ)</code></pre>', 1),
                ('<h2>Асимметричное шифрование</h2><p>Использует пару ключей: публичный и приватный.</p><h3>RSA:</h3><ul><li>Публичный ключ — для шифрования</li><li>Приватный ключ — для расшифрования</li></ul><h3>Применение:</h3><ul><li>HTTPS/TLS</li><li>Цифровые подписи</li><li>Обмен ключами</li></ul><h3>Пример:</h3><pre><code>зашифрованный = encrypt_rsa(данные, публичный_ключ)\nрасшифрованный = decrypt_rsa(зашифрованный, приватный_ключ)</code></pre>', 2),
            ]
            for text, order in contents_sec1:
                content = Content(topic_id=topics11[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_sec2 = [
                ('<h2>Аутентификация</h2><p>Аутентификация — проверка identity пользователя.</p><h3>Факторы:</h3><ul><li><strong>Something you know</strong> — пароль, PIN</li><li><strong>Something you have</strong> — токен, смарткарта</li><li><strong>Something you are</strong> — биометрия</li></ul><h3>Многофакторная аутентификация (MFA):</h3><p>Комбинация двух или более факторов.</p>', 1),
                ('<h2>OAuth 2.0 и JWT</h2><p><strong>OAuth 2.0</strong> — протокол авторизации.</p><pre><code>1. Пользователь нажимает "Войти через Google"\n2. Перенаправление на Google\n3. Пользователь даёт согласие\n4. Google возвращает код\n5. Сервер обменивает код на токен</code></pre><p><strong>JWT (JSON Web Token)</strong> — токен для передачи данных.</p><pre><code>eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4ifQ.abc123</code></pre><h3>Структура:</h3><ul><li>Header</li><li>Payload</li><li>Signature</li></ul>', 2),
            ]
            for text, order in contents_sec2:
                content = Content(topic_id=topics11[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_sec3 = [
                ('<h2>Firewall</h2><p>Межсетевой экран — фильтрует сетевой трафик.</p><h3>Типы:</h3><ul><li><strong>Packet Filter</strong> — фильтрация по IP/портам</li><li><strong>Stateful Inspection</strong> — отслеживание состояния соединений</li><li><strong>Application Layer</strong> — фильтрация на уровне приложений</li></ul><h3>Правила:</h3><pre><code>iptables -A INPUT -p tcp --dport 22 -j ACCEPT\niptables -A INPUT -p tcp --dport 80 -j ACCEPT\niptables -A INPUT -j DROP</code></pre>', 1),
                ('<h2>IDS/IPS</h2><p><strong>IDS</strong> — система обнаружения вторжений</p><p><strong>IPS</strong> — система предотвращения вторжений</p><h3>Snort — популярный IDS:</h3><pre><code>alert tcp any any -> any 80 (msg:"HTTP request"; sid:1000001;)</code></pre><h3>Типы атак:</h3><ul><li>DoS/DDoS</li><li>SQL Injection</li><li>XSS</li><li>Brute Force</li></ul>', 2),
            ]
            for text, order in contents_sec3:
                content = Content(topic_id=topics11[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 11: Информационная безопасность')

            topic_crypto = Topic.query.filter_by(title='Основы криптографии').first()
            if topic_crypto:
                test_sec = Test.query.filter_by(title='Тест: Криптография').first()
                if not test_sec:
                    test_sec = Test(
                        topic_id=topic_crypto.id,
                        title='Тест: Криптография',
                        description='Проверка знаний криптографии',
                        passing_score=70
                    )
                    db.session.add(test_sec)
                    db.session.commit()

                    questions_sec = [
                        {'question_type': 'single', 'question_text': 'Какой алгоритм использует пару ключей (публичный/приватный)?', 'options': ['AES', 'DES', 'RSA', 'ChaCha20'], 'correct_answer': 'RSA', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Что такое MFA?', 'options': ['Многофункциональная аутентификация', 'Многофакторная аутентификация', 'Модифицированный файловый доступ', 'Минимальный порог безопасности'], 'correct_answer': 'Многофакторная аутентификация', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите факторы аутентификации:', 'options': ['Something you know', 'Something you have', 'Something you want', 'Something you are'], 'correct_answer': ['Something you know', 'Something you have', 'Something you are'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Как расшифровывается JWT?', 'correct_answer': 'JSON Web Token', 'order_index': 4},
                    ]
                    for q_data in questions_sec:
                        question = Question(test_id=test_sec.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Криптография')

        section12 = Section.query.filter_by(title='UI/UX Дизайн').first()
        if not section12:
            section12 = Section(
                title='UI/UX Дизайн',
                description='Основы проектирования пользовательских интерфейсов',
                order_index=12
            )
            db.session.add(section12)
            db.session.commit()

            topics12_data = [
                ('Принципы UX дизайна', 1),
                ('UI компоненты', 2),
                ('Прототипирование', 3),
            ]
            for title, order in topics12_data:
                topic = Topic(section_id=section12.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics12 = Topic.query.filter_by(section_id=section12.id).order_by(Topic.order_index).all()

            contents_ui1 = [
                ('<h2>Что такое UX?</h2><p>UX (User Experience) — опыт взаимодействия пользователя с продуктом.</p><h3>Критерии хорошего UX:</h3><ul><li><strong>Usability</strong> — простота использования</li><li><strong>Accessibility</strong> — доступность</li><li><strong>Findability</strong> — лёгкость нахождения</li><li><strong>Credibility</strong> — доверие</li><li><strong>Desirability</strong> — привлекательность</li></ul><h3>User Journey Map:</h3><p>Карта пути пользователя — визуализация всех точек контакта.</p>', 1),
                ('<h2>Принципы Юзабилити</h2><ol><li><strong>Visibility</strong> — видимость статуса системы</li><li><strong>Match</strong> — соответствие реальному миру</li><li><strong>Control</strong> — контроль пользователя</li><li><strong>Consistency</strong> — последовательность</li><li><strong>Error prevention</strong> — предотвращение ошибок</li><li><strong>Recognition</strong> — узнавание, а не вспоминание</li><li><strong>Flexibility</strong> — гибкость использования</li><li><strong>Aesthetic</strong> — эстетика и минимализм</li><li><strong>Help</strong> — помощь и документация</li></ol>', 2),
            ]
            for text, order in contents_ui1:
                content = Content(topic_id=topics12[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_ui2 = [
                ('<h2>Типографика</h2><p>Типографика — основа визуального дизайна.</p><h3>Параметры шрифта:</h3><ul><li><strong>Font Family</strong> — гарнитура</li><li><strong>Font Size</strong> — размер (16px минимум для body)</li><li><strong>Line Height</strong> — межстрочный интервал (1.5-1.7)</li><li><strong>Font Weight</strong> — начертание</li><li><strong>Letter Spacing</strong> — межбуквенный интервал</li></ul><h3>Иерархия:</h3><ul><li>H1 — 32-48px</li><li>H2 — 24-32px</li><li>H3 — 18-24px</li><li>Body — 14-18px</li></ul>', 1),
                ('<h2>Цветовая модель</h2><p>Цвета влияют на восприятие и эмоции.</p><h3>Гармонии:</h3><ul><li><strong>Complementary</strong> — дополнительные</li><li><strong>Analogous</strong> — аналоговые</li><li><strong>Triadic</strong> — триадные</li><li><strong>Monochromatic</strong> — монохромные</li></ul><h3>Инструменты:</h3><ul><li>Adobe Color</li><li>Coolors.co</li><li>Material Design Palette</li></ul><h3>Accessibility:</h3><p>Контрастность минимум 4.5:1 для текста.</p>', 2),
            ]
            for text, order in contents_ui2:
                content = Content(topic_id=topics12[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_ui3 = [
                ('<h2>Figma</h2><p>Figma — веб-инструмент для дизайна интерфейсов.</p><h3>Основы:</h3><ul><li><strong>Frames</strong> — фреймы (экраны)</li><li><strong>Components</strong> — переиспользуемые элементы</li><li><strong>Auto Layout</strong> — автоматическая разметка</li><li><strong>Prototyping</strong> — создание интерактивных прототипов</li></ul><h3>Горячие клавиши:</h3><ul><li><strong>R</strong> — прямоугольник</li><li><strong>O</strong> — овал</li><li><strong>T</strong> — текст</li><li><strong>P</strong> — перо</li><li><strong>Ctrl+D</strong> — дублировать</li></ul>', 1),
                ('<h2>Wireframing</h2><p>Wireframe — схематичный макет без детального дизайна.</p><h3>Уровни:</h3><ol><li><strong>Low-fidelity</strong> — простые блоки</li><li><strong>Mid-fidelity</strong> — с текстом и базовой стилизацией</li><li><strong>High-fidelity</strong> — близко к финальному дизайну</li></ol><h3>Инструменты:</h3><ul><li>Figma</li><li>Sketch</li><li>Adobe XD</li><li>Balsamiq</li></ul>', 2),
            ]
            for text, order in contents_ui3:
                content = Content(topic_id=topics12[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 12: UI/UX Дизайн')

            topic_ux = Topic.query.filter_by(title='Принципы UX дизайна').first()
            if topic_ux:
                test_ui = Test.query.filter_by(title='Тест: UX дизайн').first()
                if not test_ui:
                    test_ui = Test(
                        topic_id=topic_ux.id,
                        title='Тест: UX дизайн',
                        description='Проверка знаний UX дизайна',
                        passing_score=70
                    )
                    db.session.add(test_ui)
                    db.session.commit()

                    questions_ui = [
                        {'question_type': 'single', 'question_text': 'Что означает UX?', 'options': ['User Experience', 'Universal Exchange', 'Unique Elements', 'Unified Extension'], 'correct_answer': 'User Experience', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какой минимальный размер шрифта для основного текста?', 'options': ['12px', '14px', '16px', '18px'], 'correct_answer': '16px', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите критерии хорошего UX:', 'options': ['Usability', 'Complexity', 'Accessibility', 'Desirability'], 'correct_answer': ['Usability', 'Accessibility', 'Desirability'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Какой инструмент используется для создания wireframe?', 'correct_answer': 'Figma', 'order_index': 4},
                    ]
                    for q_data in questions_ui:
                        question = Question(test_id=test_ui.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: UX дизайн')

        section13 = Section.query.filter_by(title='Управление проектами').first()
        if not section13:
            section13 = Section(
                title='Управление проектами',
                description='Методологии и инструменты управления IT-проектами',
                order_index=13
            )
            db.session.add(section13)
            db.session.commit()

            topics13_data = [
                ('Agile и Scrum', 1),
                ('Kanban', 2),
                ('Управление рисками', 3),
            ]
            for title, order in topics13_data:
                topic = Topic(section_id=section13.id, title=title, order_index=order)
                db.session.add(topic)
            db.session.commit()

            topics13 = Topic.query.filter_by(section_id=section13.id).order_by(Topic.order_index).all()

            contents_pm1 = [
                ('<h2>Agile Manifesto</h2><p>Agile — итеративный подход к разработке.</p><h3>Ценности:</h3><ol><li>Люди и взаимодействие важнее процессов и инструментов</li><li>Работающий продукт важнее документации</li><li>Сотрудничество с клиентом важнее контрактов</li><li>Готовность к изменениям важнее следования плану</li></ol><h3>Принципы:</h3><ul><li>Ранняя и частая доставка ценности</li><li>Приветствие изменений</li><li>Короткие итерации</li><li>Ежедневный стендап</li></ul>', 1),
                ('<h2>Scrum</h2><p>Scrum — фреймворк для Agile.</p><h3>Артефакты:</h3><ul><li><strong>Product Backlog</strong> — список требований</li><li><strong>Sprint Backlog</strong> — задачи на спринт</li><li><strong>Increment</strong> — готовый инкремент</li></ul><h3>Церемонии:</h3><ul><li><strong>Sprint Planning</strong> — планирование спринта</li><li><strong>Daily Standup</strong> — ежедневный митинг</li><li><strong>Sprint Review</strong> — демонстрация</li><li><strong>Sprint Retrospective</strong> — ретроспектива</li></ul><h3>Роли:</h3><ul><li>Product Owner</li><li>Scrum Master</li><li>Development Team</li></ul>', 2),
            ]
            for text, order in contents_pm1:
                content = Content(topic_id=topics13[0].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_pm2 = [
                ('<h2>Kanban</h2><p>Kanban — визуальный метод управления потоком работ.</p><h3>Принципы:</h3><ol><li>Визуализировать поток работы</li><li>Ограничить WIP (Work in Progress)</li><li>Управлять потоком</li><li>Делать политики явными</li><li>Обратная связь по циклу</li><li>Улучшать совместно</li></ol><h3>Доска Kanban:</h3><pre><code>| To Do | In Progress | Done |\n| task1 |   task3     | task5|\n| task2 |             | task6|</code></pre><h3>Метрики:</h3><ul><li>Lead Time</li><li>Cycle Time</li><li>Throughput</li></ul>', 1),
                ('<h2>Jira</h2><p>Jira — популярный инструмент для управления проектами.</p><h3>Типы задач:</h3><ul><li><strong>Epic</strong> — большая история</li><li><strong>Story</strong> — пользовательская история</li><li><strong>Task</strong> — задача</li><li><strong>Bug</strong> — ошибка</li><li><strong>Subtask</strong> — подзадача</li></ul><h3>Статусы:</h3><ul><li>To Do</li><li>In Progress</li><li>In Review</li><li>Done</li></ul>', 2),
            ]
            for text, order in contents_pm2:
                content = Content(topic_id=topics13[1].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            contents_pm3 = [
                ('<h2>Идентификация рисков</h2><p>Риск — неопределённое событие, которое может повлиять на проект.</p><h3>Типы рисков:</h3><ul><li><strong>Технические</strong> — технологии, архитектура</li><li><strong>Коммерческие</strong> — рынок, конкуренты</li><li><strong>Операционные</strong> — процессы, люди</li><li><strong>Юридические</strong> — регуляторные изменения</li></ul><h3>Методы идентификации:</h3><ul><li>Мозговой штурм</li><li>Метод Дельфи</li><li>Анализ SWOT</li><li>Чек-листы</li></ul>', 1),
                ('<h2>Оценка и управление рисками</h2><h3>Матрица вероятности/влияния:</h3><table border="1"><tr><th></th><th>Low Impact</th><th>Medium Impact</th><th>High Impact</th></tr><tr><td>High Probability</td><td>Medium</td><td>High</td><td>Critical</td></tr><tr><td>Medium Probability</td><td>Low</td><td>Medium</td><td>High</td></tr><tr><td>Low Probability</td><td>Low</td><td>Low</td><td>Medium</td></tr></table><h3>Стратегии:</h3><ul><li><strong>Mitigate</strong> — снизить вероятность/влияние</li><li><strong>Transfer</strong> — передать (страховка)</li><li><strong>Accept</strong> — принять</li><li><strong>Avoid</strong> — избежать</li><li><strong>Escalate</strong> — эскалировать</li></ul>', 2),
            ]
            for text, order in contents_pm3:
                content = Content(topic_id=topics13[2].id, content_type='text', content_text=text, order_index=order)
                db.session.add(content)

            db.session.commit()
            print(f'Created section 13: Управление проектами')

            topic_agile = Topic.query.filter_by(title='Agile и Scrum').first()
            if topic_agile:
                test_pm = Test.query.filter_by(title='Тест: Agile/Scrum').first()
                if not test_pm:
                    test_pm = Test(
                        topic_id=topic_agile.id,
                        title='Тест: Agile/Scrum',
                        description='Проверка знаний Agile и Scrum',
                        passing_score=70
                    )
                    db.session.add(test_pm)
                    db.session.commit()

                    questions_pm = [
                        {'question_type': 'single', 'question_text': 'Кто владеет Product Backlog в Scrum?', 'options': ['Scrum Master', 'Product Owner', 'Development Team', 'Stakeholder'], 'correct_answer': 'Product Owner', 'order_index': 1},
                        {'question_type': 'single', 'question_text': 'Какой артефакт Scrum содержит задачи на текущий спринт?', 'options': ['Product Backlog', 'Sprint Backlog', 'Increment', 'Burndown Chart'], 'correct_answer': 'Sprint Backlog', 'order_index': 2},
                        {'question_type': 'multiple', 'question_text': 'Выберите церемонии Scrum:', 'options': ['Sprint Planning', 'Daily Standup', 'Code Review', 'Sprint Retrospective'], 'correct_answer': ['Sprint Planning', 'Daily Standup', 'Sprint Retrospective'], 'order_index': 3},
                        {'question_type': 'text', 'question_text': 'Как называется итерация в Scrum?', 'correct_answer': 'Sprint', 'order_index': 4},
                    ]
                    for q_data in questions_pm:
                        question = Question(test_id=test_pm.id)
                        question.question_type = q_data['question_type']
                        question.question_text = q_data['question_text']
                        question.order_index = q_data['order_index']
                        if q_data['question_type'] in ['single', 'multiple']:
                            question.set_options(q_data['options'])
                            question.correct_answer = json.dumps([q_data['correct_answer']] if q_data['question_type'] == 'single' else q_data['correct_answer'])
                        else:
                            question.correct_answer = json.dumps(q_data['correct_answer'])
                        db.session.add(question)
                    db.session.commit()
                    print('Created test: Agile/Scrum')

        print('Demo content loaded successfully!')
        print(f'Admin user: admin / admin123')
        print(f'Sections: {Section.query.count()}')
        print(f'Topics: {Topic.query.count()}')
        print(f'Tests: {Test.query.count()}')
        print(f'Questions: {Question.query.count()}')