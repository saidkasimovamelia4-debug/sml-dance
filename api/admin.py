from django.contrib import admin
from .models import TrialApplication, Feature, Program, ProgramItem, Coach, CoachAchievement, Hero

@admin.register(TrialApplication)
class TrialApplicationAdmin(admin.ModelAdmin):
    list_display = ('child_name', 'phone', 'age_group', 'status', 'created_at')
    list_filter = ('status', 'age_group', 'created_at')
    search_fields = ('child_name', 'phone')
    ordering = ('-created_at',)

@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('title_en', 'title_ru', 'icon_name', 'order')
    list_editable = ('order',)
    ordering = ('order',)

class ProgramItemInline(admin.TabularInline):
    model = ProgramItem
    extra = 1

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('title_en', 'title_ru', 'order')
    list_editable = ('order',)
    inlines = [ProgramItemInline]
    ordering = ('order',)

class CoachAchievementInline(admin.TabularInline):
    model = CoachAchievement
    extra = 1

@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = ('name_en', 'name_ru')
    inlines = [CoachAchievementInline]

@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('invite_en', 'title_en')

