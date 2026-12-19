from rest_framework import serializers
from .models import TrialApplication, Feature, Program, ProgramItem, Coach, CoachAchievement, Hero

class TrialApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrialApplication
        fields = '__all__'

class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feature
        fields = '__all__'

class ProgramItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgramItem
        fields = ['id', 'name_en', 'name_ru', 'order']

class ProgramSerializer(serializers.ModelSerializer):
    items = ProgramItemSerializer(many=True, read_only=True)

    class Meta:
        model = Program
        fields = ['id', 'title_en', 'title_ru', 'description_en', 'description_ru', 'image', 'order', 'items']

class CoachAchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoachAchievement
        fields = ['id', 'text_en', 'text_ru', 'order', 'icon_name']

class CoachSerializer(serializers.ModelSerializer):
    achievements = CoachAchievementSerializer(many=True, read_only=True)

    class Meta:
        model = Coach
        fields = '__all__'

class HeroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hero
        fields = '__all__'
