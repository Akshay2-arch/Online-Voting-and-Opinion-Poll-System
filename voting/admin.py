from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Election, Candidate

#Register the Election and Candidate models 
@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'created_by',
        'start_date',
        'end_date',
        'is_active',
    )

    list_filter = ('is_active',)


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'election',
        'created_at',
    )