from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.DashboardStatsView.as_view()),

    path('groups/', views.GroupListView.as_view()),
    path('groups/<int:pk>/', views.GroupDetailView.as_view()),

    path('staff/', views.StaffListView.as_view()),
    path('staff/<int:pk>/', views.StaffDetailView.as_view()),

    path('children/', views.ChildListView.as_view()),
    path('children/<int:pk>/', views.ChildDetailView.as_view()),

    path('attendance/', views.AttendanceListView.as_view()),
    path('attendance/<int:pk>/', views.AttendanceDetailView.as_view()),

    path('announcements/', views.AnnouncementListView.as_view()),
    path('announcements/<int:pk>/', views.AnnouncementDetailView.as_view()),

    path('menu/', views.MenuListView.as_view()),
    path('menu/<int:pk>/', views.MenuDetailView.as_view()),
]
