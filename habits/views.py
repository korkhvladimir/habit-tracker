from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from .models import Habit, Profile, HabitLog
from .forms import HabitForm
from django.utils import timezone

class HabitListView(LoginRequiredMixin, ListView):
    model = Habit
    template_name = 'habits/habit_list.html'
    context_object_name = 'habits'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().filter(user=self.request.user)
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(name__icontains=query)
        return queryset

class HabitCreateView(LoginRequiredMixin, CreateView):
    model = Habit
    form_class = HabitForm
    template_name = 'habits/habit_form.html'
    success_url = reverse_lazy('habit_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class HabitUpdateView(LoginRequiredMixin, UpdateView):
    model = Habit
    form_class = HabitForm
    template_name = 'habits/habit_form.html'
    success_url = reverse_lazy('habit_list')

class HabitDeleteView(LoginRequiredMixin, DeleteView):
    model = Habit
    template_name = 'habits/habit_confirm_delete.html'
    success_url = reverse_lazy('habit_list')

@login_required
def complete_habit(request, pk):
    habit = get_object_or_404(Habit, pk=pk, user=request.user)
    today = timezone.now().date()
    if not HabitLog.objects.filter(habit=habit, completed_at__date=today).exists():
        HabitLog.objects.create(habit=habit)
        profile, created = Profile.objects.get_or_create(user=request.user)
        profile.add_experience(habit.points_reward)
        habit.is_completed_today = True
        habit.save()
    return redirect('habit_list')