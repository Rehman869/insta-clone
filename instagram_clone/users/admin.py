from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'bio', 'website', 'followers_count', 'following_count', 'posts_count']
    list_filter = ['followers_count', 'following_count', 'posts_count']
    search_fields = ['user__username', 'bio']
