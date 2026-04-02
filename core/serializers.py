from rest_framework import serializers
from .models import Group, Staff, Child, Attendance, Announcement, Menu


class GroupSerializer(serializers.ModelSerializer):
    member_count = serializers.ReadOnlyField()

    class Meta:
        model = Group
        fields = '__all__'


class StaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = '__all__'


class ChildSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    group_name = serializers.CharField(source='group.name', read_only=True)

    class Meta:
        model = Child
        fields = '__all__'


class AttendanceSerializer(serializers.ModelSerializer):
    child_name = serializers.CharField(source='child.full_name', read_only=True)
    group_name = serializers.CharField(source='child.group.name', read_only=True)

    class Meta:
        model = Attendance
        fields = '__all__'


class AnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields = '__all__'


class MenuSerializer(serializers.ModelSerializer):
    day_name = serializers.CharField(source='get_day_display', read_only=True)

    class Meta:
        model = Menu
        fields = '__all__'
