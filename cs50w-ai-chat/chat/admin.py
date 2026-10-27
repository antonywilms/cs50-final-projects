from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, ChatLog, PersonalityOption

# Register your models here.
class ChatLogAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "timestamp", "query", "response", "personality_option")


class PersonalityOptionAdmin(admin.ModelAdmin):
    list_display = ("id", "personality", "name", "behavior", "temperature")


admin.site.register(User, UserAdmin)
admin.site.register(ChatLog, ChatLogAdmin)
admin.site.register(PersonalityOption, PersonalityOptionAdmin)