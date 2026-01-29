from django.contrib import admin
from .models import Post, Comment, Follow


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['author', 'caption', 'created_at', 'updated_at', 'total_likes']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['author__username', 'caption']
    readonly_fields = ['total_likes']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'author', 'text', 'created_at']
    list_filter = ['created_at']
    search_fields = ['author__username', 'text']


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ['follower', 'following', 'created_at']
    list_filter = ['created_at']
    search_fields = ['follower__username', 'following__username']
