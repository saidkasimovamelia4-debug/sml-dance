from django.db import models

class TrialApplication(models.Model):
    AGE_CHOICES = [
        ('4-6', '4-6 years'),
        ('7-9', '7-9 years'),
        ('10-12', '10-12 years'),
        ('13+', '13+ years'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('contacted', 'Contacted'),
        ('resolved', 'Resolved'),
    ]

    child_name = models.CharField(max_length=255, verbose_name="Child's Name")
    phone = models.CharField(max_length=20, verbose_name="Phone Number")
    age_group = models.CharField(max_length=10, choices=AGE_CHOICES, verbose_name="Age Group")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.child_name} ({self.phone})"

class Feature(models.Model):
    title_en = models.CharField(max_length=255)
    title_ru = models.CharField(max_length=255)
    description_en = models.TextField()
    description_ru = models.TextField()
    icon_name = models.CharField(max_length=50, help_text="e.g., Sparkles, Users, Heart")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title_en

class Program(models.Model):
    title_en = models.CharField(max_length=255)
    title_ru = models.CharField(max_length=255)
    description_en = models.TextField()
    description_ru = models.TextField()
    image = models.ImageField(upload_to='programs/', blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title_en

class ProgramItem(models.Model):
    program = models.ForeignKey(Program, related_name='items', on_delete=models.CASCADE)
    name_en = models.CharField(max_length=255)
    name_ru = models.CharField(max_length=255)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name_en

class Coach(models.Model):
    name_en = models.CharField(max_length=255)
    name_ru = models.CharField(max_length=255)
    mentor_title_en = models.CharField(max_length=255, default="Your Lead Inspirer")
    mentor_title_ru = models.CharField(max_length=255, default="Ваш главный вдохновитель")
    title_en = models.CharField(max_length=255, default="Inspiration &")
    title_ru = models.CharField(max_length=255, default="Вдохновение и")
    experience_en = models.CharField(max_length=255, default="Mastery")
    experience_ru = models.CharField(max_length=255, default="Мастерство")
    image = models.ImageField(upload_to='coaches/', blank=True, null=True)

    def __str__(self):
        return self.name_en

class CoachAchievement(models.Model):
    coach = models.ForeignKey(Coach, related_name='achievements', on_delete=models.CASCADE)
    text_en = models.TextField()
    text_ru = models.TextField()
    order = models.IntegerField(default=0)
    icon_name = models.CharField(max_length=50, blank=True, null=True, help_text="e.g., Award, Star, Music, Heart")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.coach.name_en} - Achievement {self.order}"

class Hero(models.Model):
    invite_en = models.CharField(max_length=255, default="Inviting children to the world of dance")
    invite_ru = models.CharField(max_length=255, default="Приглашаем детей в мир танца")
    title_en = models.CharField(max_length=255, default="Unleash Your Child's")
    title_ru = models.CharField(max_length=255, default="Раскройте")
    artistry_en = models.CharField(max_length=255, default="Artistry")
    artistry_ru = models.CharField(max_length=255, default="Артистизм")
    desc_en = models.TextField(default="Here, children learn to move beautifully, become more confident, and find new friends in an atmosphere of care and professionalism.")
    desc_ru = models.TextField(default="Здесь ребёнок научится красиво двигаться, станет увереннее и найдёт новых друзей в атмосфере заботы и профессионализма.")
    image = models.ImageField(upload_to='hero/', blank=True, null=True)

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Section"

    def __str__(self):
        return "Main Page Hero Section"
