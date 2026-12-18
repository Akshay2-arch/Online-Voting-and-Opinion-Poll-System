
# Register your models here.

#allow admin to  view and manage user profiles and roles from the django admin panel
from django.contrib import admin
from .models import Profile, Vote

admin.site.register(Profile)


admin.site.register(Vote)