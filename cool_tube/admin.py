from django.contrib import admin
from .models import Category, Content, Comment, Profile, PlayList

# Register your models here.
admin.site.register(Category)
admin.site.register(Content)
admin.site.register(Comment)
admin.site.register(Profile)
admin.site.register(PlayList)



