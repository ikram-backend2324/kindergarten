from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.utils import timezone
from datetime import date

from .models import Group, Staff, Child, Attendance, Announcement, Menu
from .serializers import (
    GroupSerializer, StaffSerializer, ChildSerializer,
    AttendanceSerializer, AnnouncementSerializer, MenuSerializer
)


# ─── Dashboard Stats ────────────────────────────────────────────────────────
class DashboardStatsView(APIView):
    def get(self, request):
        today = date.today()
        total_children = Child.objects.filter(is_active=True).count()
        total_staff = Staff.objects.count()
        total_groups = Group.objects.count()

        today_attendance = Attendance.objects.filter(date=today)
        present_today = today_attendance.filter(status='present').count()
        attendance_rate = round((present_today / total_children * 100) if total_children else 0, 1)

        return Response({
            'total_children': total_children,
            'total_staff': total_staff,
            'total_groups': total_groups,
            'present_today': present_today,
            'attendance_rate': attendance_rate,
            'today': str(today),
        })


# ─── Group Views ─────────────────────────────────────────────────────────────
class GroupListView(APIView):
    def get(self, request):
        groups = Group.objects.all()
        return Response(GroupSerializer(groups, many=True).data)

    def post(self, request):
        s = GroupSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)


class GroupDetailView(APIView):
    def get(self, request, pk):
        obj = get_object_or_404(Group, pk=pk)
        return Response(GroupSerializer(obj).data)

    def put(self, request, pk):
        obj = get_object_or_404(Group, pk=pk)
        s = GroupSerializer(obj, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        get_object_or_404(Group, pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ─── Staff Views ─────────────────────────────────────────────────────────────
class StaffListView(APIView):
    def get(self, request):
        staff = Staff.objects.all()
        return Response(StaffSerializer(staff, many=True).data)

    def post(self, request):
        s = StaffSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)


class StaffDetailView(APIView):
    def get(self, request, pk):
        obj = get_object_or_404(Staff, pk=pk)
        return Response(StaffSerializer(obj).data)

    def put(self, request, pk):
        obj = get_object_or_404(Staff, pk=pk)
        s = StaffSerializer(obj, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        get_object_or_404(Staff, pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ─── Child Views ─────────────────────────────────────────────────────────────
class ChildListView(APIView):
    def get(self, request):
        qs = Child.objects.filter(is_active=True).select_related('group')
        group_id = request.query_params.get('group')
        if group_id:
            qs = qs.filter(group_id=group_id)
        return Response(ChildSerializer(qs, many=True).data)

    def post(self, request):
        s = ChildSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)


class ChildDetailView(APIView):
    def get(self, request, pk):
        obj = get_object_or_404(Child, pk=pk)
        return Response(ChildSerializer(obj).data)

    def put(self, request, pk):
        obj = get_object_or_404(Child, pk=pk)
        s = ChildSerializer(obj, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        obj = get_object_or_404(Child, pk=pk)
        obj.is_active = False
        obj.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ─── Attendance Views ─────────────────────────────────────────────────────────
class AttendanceListView(APIView):
    def get(self, request):
        qs = Attendance.objects.select_related('child', 'child__group')
        date_param = request.query_params.get('date')
        group_param = request.query_params.get('group')
        if date_param:
            qs = qs.filter(date=date_param)
        if group_param:
            qs = qs.filter(child__group_id=group_param)
        return Response(AttendanceSerializer(qs, many=True).data)

    def post(self, request):
        # Support bulk save: list of records
        data = request.data
        if isinstance(data, list):
            results = []
            for item in data:
                child_id = item.get('child')
                att_date = item.get('date')
                att_status = item.get('status', 'present')
                note = item.get('note', '')
                obj, _ = Attendance.objects.update_or_create(
                    child_id=child_id, date=att_date,
                    defaults={'status': att_status, 'note': note}
                )
                results.append(AttendanceSerializer(obj).data)
            return Response(results, status=status.HTTP_200_OK)

        s = AttendanceSerializer(data=data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)


class AttendanceDetailView(APIView):
    def put(self, request, pk):
        obj = get_object_or_404(Attendance, pk=pk)
        s = AttendanceSerializer(obj, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        get_object_or_404(Attendance, pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ─── Announcement Views ───────────────────────────────────────────────────────
class AnnouncementListView(APIView):
    def get(self, request):
        items = Announcement.objects.all()
        return Response(AnnouncementSerializer(items, many=True).data)

    def post(self, request):
        s = AnnouncementSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)


class AnnouncementDetailView(APIView):
    def put(self, request, pk):
        obj = get_object_or_404(Announcement, pk=pk)
        s = AnnouncementSerializer(obj, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        get_object_or_404(Announcement, pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ─── Menu Views ───────────────────────────────────────────────────────────────
class MenuListView(APIView):
    def get(self, request):
        menus = Menu.objects.all()
        return Response(MenuSerializer(menus, many=True).data)

    def post(self, request):
        s = MenuSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)


class MenuDetailView(APIView):
    def put(self, request, pk):
        obj = get_object_or_404(Menu, pk=pk)
        s = MenuSerializer(obj, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        get_object_or_404(Menu, pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
