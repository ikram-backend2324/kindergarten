import os
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date, timedelta
from core.models import Group, Staff, Child, Announcement, Menu
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = 'Seed database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('🌱 Seeding database...')

        # Groups
        groups_data = [
            {'name': 'Sunflowers', 'age_range': '2–3 years', 'capacity': 15, 'description': 'Toddlers learning through play'},
            {'name': 'Butterflies', 'age_range': '3–4 years', 'capacity': 20, 'description': 'Creative & curious explorers'},
            {'name': 'Rainbows', 'age_range': '4–5 years', 'capacity': 20, 'description': 'Ready for school adventures'},
            {'name': 'Stars', 'age_range': '5–6 years', 'capacity': 18, 'description': 'Pre-school preparation group'},
        ]
        groups = []
        for gd in groups_data:
            g, _ = Group.objects.get_or_create(name=gd['name'], defaults=gd)
            groups.append(g)

        # Staff
        staff_data = [
            {'full_name': 'Malika Yusupova', 'role': 'director', 'phone': '+998901234567', 'email': 'malika@kinder.uz'},
            {'full_name': 'Dilnoza Karimova', 'role': 'teacher',  'phone': '+998901234568', 'email': 'dilnoza@kinder.uz'},
            {'full_name': 'Nodira Tosheva',   'role': 'teacher',  'phone': '+998901234569', 'email': 'nodira@kinder.uz'},
            {'full_name': 'Aziz Rahimov',     'role': 'assistant','phone': '+998901234570'},
            {'full_name': 'Gulnora Saidova',  'role': 'nurse',    'phone': '+998901234571'},
            {'full_name': 'Baxtiyor Umarov',  'role': 'cook',     'phone': '+998901234572'},
        ]
        for sd in staff_data:
            Staff.objects.get_or_create(full_name=sd['full_name'], defaults={**sd, 'joined_date': date(2022, 9, 1)})

        # Children
        children_data = [
            {'full_name': 'Alisher Nazarov',   'birth_date': date(2020, 3, 15), 'group': groups[1], 'parent_name': 'Husan Nazarov',   'parent_phone': '+998901111111'},
            {'full_name': 'Zulfiya Ergasheva', 'birth_date': date(2019, 7, 22), 'group': groups[2], 'parent_name': 'Barno Ergasheva',  'parent_phone': '+998901111112'},
            {'full_name': 'Temur Holiqov',     'birth_date': date(2020, 11, 5), 'group': groups[1], 'parent_name': 'Salim Holiqov',    'parent_phone': '+998901111113'},
            {'full_name': 'Shahlo Mirzayeva',  'birth_date': date(2018, 4, 18), 'group': groups[3], 'parent_name': 'Anvar Mirzayev',   'parent_phone': '+998901111114'},
            {'full_name': 'Bobur Tursunov',    'birth_date': date(2021, 1, 9),  'group': groups[0], 'parent_name': 'Kamol Tursunov',   'parent_phone': '+998901111115'},
            {'full_name': 'Nilufar Rashidova', 'birth_date': date(2019, 9, 30), 'group': groups[2], 'parent_name': 'Dilshod Rashidov', 'parent_phone': '+998901111116'},
        ]
        for cd in children_data:
            Child.objects.get_or_create(full_name=cd['full_name'], defaults=cd)

        # Announcements
        ann_data = [
            {'title': 'Welcome Back to Spring Term!', 'body': 'We are excited to welcome all children back after the holiday break. The new spring term starts with many fun activities planned.', 'author': 'Administration', 'is_pinned': True},
            {'title': 'Parent-Teacher Meeting', 'body': 'Parent-teacher meetings are scheduled for next Friday from 3PM to 6PM. Please book your slot via the front desk.', 'author': 'Malika Yusupova'},
            {'title': 'Health Reminder', 'body': 'Please ensure your child is up to date with vaccinations. Our nurse Gulnora is available for health checks every Tuesday.', 'author': 'Nurse Gulnora'},
        ]
        for ad in ann_data:
            Announcement.objects.get_or_create(title=ad['title'], defaults=ad)

        # Menu
        menu_data = [
            {'day': 1, 'breakfast': 'Oatmeal with honey & berries', 'lunch': 'Chicken soup, rice pilaf', 'snack': 'Apple slices & crackers', 'dinner': 'Vegetable stew'},
            {'day': 2, 'breakfast': 'Scrambled eggs & toast', 'lunch': 'Beef meatballs, mashed potato', 'snack': 'Banana & yogurt', 'dinner': 'Pasta with cheese'},
            {'day': 3, 'breakfast': 'Semolina porridge & jam', 'lunch': 'Fish baked with veggies', 'snack': 'Orange & nuts', 'dinner': 'Buckwheat with chicken'},
            {'day': 4, 'breakfast': 'Pancakes & sour cream', 'lunch': 'Pea soup, chicken cutlet', 'snack': 'Pear & biscuits', 'dinner': 'Rice with vegetables'},
            {'day': 5, 'breakfast': 'Cheese sandwich & cocoa', 'lunch': 'Lagman noodle soup', 'snack': 'Fruit salad', 'dinner': 'Manti with sour cream'},
        ]
        for md in menu_data:
            Menu.objects.get_or_create(day=md['day'], defaults=md)

        self.stdout.write(self.style.SUCCESS('✅ Database seeded successfully!'))
        User = get_user_model()

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123'
            )
            self.stdout.write(self.style.SUCCESS('✅ Superuser created'))


