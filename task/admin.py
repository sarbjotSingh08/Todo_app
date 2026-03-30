from django.contrib import admin

# Register your models here.
from .models import todo_tasks

admin.site.register(todo_tasks)