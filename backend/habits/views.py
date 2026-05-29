from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Prefetch
from django.utils import timezone
from .models import Habit, HabitLog
from .serializers import HabitSerializer, HabitLogSerializer


class HabitViewSet(viewsets.ModelViewSet):
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # ORM-фильтрация по владельцу (лаб 16) + предзагрузка лога за сегодня одним запросом.
        today = timezone.now().date()
        return (
            Habit.objects.filter(owner=self.request.user)
            .prefetch_related(
                Prefetch(
                    "logs",
                    queryset=HabitLog.objects.filter(date=today),
                    to_attr="today_logs",
                )
            )
            .order_by("created_at")
        )

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(
        detail=True,
        methods=["post"],
        url_path="counter/(?P<op>increment|decrement|reset)",
    )
    def counter(self, request, pk=None, op=None):
        habit = self.get_object()
        today = timezone.now().date()
        log, _ = HabitLog.objects.get_or_create(habit=habit, date=today)

        if op == "increment":
            log.count += 1
        elif op == "decrement":
            log.count = max(0, log.count - 1)
        elif op == "reset":
            log.count = 0
        log.save(update_fields=["count"])

        return Response(HabitLogSerializer(log).data)
