from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'status', 'remarks', 'created_at')
    list_filter = ('status', 'date')
    search_fields = ('user__username', 'remarks')
    ordering = ('-date',)
    date_hierarchy = 'date'
    autocomplete_fields = ['user']
