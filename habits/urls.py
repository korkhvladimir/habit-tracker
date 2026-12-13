from django.urls import path
from . import views

urlpatterns = [
    path('', views.HabitListView.as_view(), name='habit_list'),
    path('habit/new/', views.HabitCreateView.as_view(), name='habit_create'),
    path('habit/<int:pk>/edit/', views.HabitUpdateView.as_view(), name='habit_update'),
    path('habit/<int:pk>/delete/', views.HabitDeleteView.as_view(), name='habit_delete'),
    path('habit/<int:pk>/complete/', views.complete_habit, name='habit_complete'),
]