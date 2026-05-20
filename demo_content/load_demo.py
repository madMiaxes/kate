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

        print('Demo content loaded successfully!')
        print(f'Admin user: admin / admin123')
        print(f'Sections: {Section.query.count()}')
        print(f'Topics: {Topic.query.count()}')
        print(f'Tests: {Test.query.count()}')
        print(f'Questions: {Question.query.count()}')