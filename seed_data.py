import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sml_dance_backend.settings')
django.setup()

from api.models import Feature, Program, ProgramItem, Coach, CoachAchievement, Hero

print("Seeding database...")

# Seed Hero
Hero.objects.all().delete()
Hero.objects.create() # defaults will be used

# Seed Features
Feature.objects.all().delete()
Feature.objects.create(order=1, title_en="Beautiful Movement", title_ru="Красивые движения", description_en="Development of plasticity and a sense of rhythm from the first lessons.", description_ru="Развитие пластики и чувства ритма с первых занятий.", icon_name="Sparkles")
Feature.objects.create(order=2, title_en="New Friends", title_ru="Новые друзья", description_en="Socialization and teamwork in a friendly environment.", description_ru="Социализация и работа в команде в дружелюбной среде.", icon_name="Users")
Feature.objects.create(order=3, title_en="Confidence", title_ru="Уверенность", description_en="Overcoming stage fright and forming a strong character.", description_ru="Преодоление страха сцены и формирование сильного характера.", icon_name="Heart")

# Seed Programs
Program.objects.all().delete()
program_images = [
  "https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?q=80&w=2069&auto=format&fit=crop",
  "https://images.unsplash.com/photo-1547153760-18fc86324498?q=80&w=1974&auto=format&fit=crop",
  "https://images.unsplash.com/photo-1518611012118-696072aa579a?q=80&w=2070&auto=format&fit=crop"
]

p1 = Program.objects.create(order=1, title_en="Latin American Program", title_ru="Латиноамериканская программа", description_en="Energy, passion, and rhythm. Perfect for developing coordination and self-confidence.", description_ru="Энергия, страсть и ритм. Идеально для развития координации и уверенности.", image=program_images[0])
for idx, name in enumerate(["Samba", "Cha-cha-cha", "Rumba", "Paso Doble", "Jive"]):
    ProgramItem.objects.create(program=p1, order=idx+1, name_en=name, name_ru=["Самба", "Ча-ча-ча", "Румба", "Пасодобль", "Джайв"][idx])

p2 = Program.objects.create(order=2, title_en="European Program", title_ru="Европейская программа", description_en="Grace, posture, and elegance. The classics of ballroom dance.", description_ru="Грация, осанка и благородство. Классика бального танца.", image=program_images[1])
for idx, name in enumerate(["Slow Waltz", "Tango", "Viennese Waltz", "Foxtrot", "Quickstep"]):
    ProgramItem.objects.create(program=p2, order=idx+1, name_en=name, name_ru=["Медленный вальс", "Танго", "Венский вальс", "Фокстрот", "Квикстеп"][idx])

p3 = Program.objects.create(order=3, title_en="Physical Training & Stretching", title_ru="ОФП и Растяжка", description_en="The foundation for any dancer. Strength, flexibility, and endurance.", description_ru="Фундамент для любого танцора. Сила, гибкость и выносливость.", image=program_images[2])
for idx, name in enumerate(["General Physical Preparation", "Stretching", "Data Development", "Plastics"]):
    ProgramItem.objects.create(program=p3, order=idx+1, name_en=name, name_ru=["Общая физическая подготовка", "Стретчинг", "Развитие данных", "Пластика"][idx])


# Seed Coach
Coach.objects.all().delete()
coach = Coach.objects.create(
    name_en="Melia", 
    name_ru="Мелия",
    mentor_title_en="Your Lead Inspirer",
    mentor_title_ru="Ваш главный вдохновитель",
    title_en="Inspiration &",
    title_ru="Вдохновение и",
    experience_en="Mastery",
    experience_ru="Мастерство",
    image="https://images.unsplash.com/photo-1535525153412-5a42439a210d?q=80&w=2070&auto=format&fit=crop"
)

achievements_en = [
    "Two-time Champion of Uzbekistan: A journey from first steps to gold medals on international stages.",
    "Grace & Skill: 1st adult sports category and a professional degree in choreography.",
    "Teaching from the Heart: Over 5 years of experience turning lessons into an exciting adventure.",
    "Personal Touch: We don't just teach dance; we ignite the unique spark in every child."
]

achievements_ru = [
    "Двукратная чемпионка Узбекистана: Путь от первых шагов до золотых медалей международных арен.",
    "Мастерство и Грация: 1-й взрослый разряд и диплом хореографического отделения.",
    "Педагогика Сердца: Более 5 лет опыта работы с детьми, превращая обучение в увлекательное приключение.",
    "Индивидуальный Подход: Мы не просто учим танцевать, мы раскрываем уникальную искру в каждом ребенке."
]

icons = ["Award", "Star", "Music", "Heart"]

for idx, ach_en in enumerate(achievements_en):
    CoachAchievement.objects.create(coach=coach, order=idx+1, text_en=ach_en, text_ru=achievements_ru[idx], icon_name=icons[idx])

print("Database seeded successfully!")
