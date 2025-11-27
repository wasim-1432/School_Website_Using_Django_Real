# marksapp/admin.py
from django.contrib import admin
from .models import *

@admin.register(ClassSection)
class ClassSectionAdmin(admin.ModelAdmin):
    list_display = ['class_name', 'section']

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(CoScholasticActivity)
class CoScholasticActivityAdmin(admin.ModelAdmin):
    list_display = ['name', 'category']
    list_filter = ['category']

admin.site.register([Session, Student, Marks, CoScholasticGrade])