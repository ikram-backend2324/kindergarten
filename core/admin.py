from django.contrib import admin
from .models import Group, Staff, Child, Attendance, Announcement, Menu

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'age_range', 'capacity', 'member_count']

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'role', 'phone', 'email']
    list_filter = ['role']

@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'group', 'birth_date', 'parent_name', 'is_active']
    list_filter = ['group', 'is_active']
    search_fields = ['full_name', 'parent_name']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['child', 'date', 'status']
    list_filter = ['date', 'status']

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'is_pinned', 'created_at']

@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ['get_day_display', 'breakfast', 'lunch', 'snack']
