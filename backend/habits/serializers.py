from rest_framework import serializers
from django.utils import timezone
from .models import Habit, HabitLog, compute_status


class HabitLogSerializer(serializers.ModelSerializer):
    status = serializers.ReadOnlyField()

    class Meta:
        model = HabitLog
        fields = ["id", "date", "count", "status"]


class HabitSerializer(serializers.ModelSerializer):
    today_log = serializers.SerializerMethodField()

    class Meta:
        model = Habit
        fields = ["id", "title", "target", "created_at", "today_log"]
        read_only_fields = ["id", "created_at"]

    def validate_title(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Название не может быть пустым.")
        return value

    def validate_target(self, value):
        if value < 1:
            raise serializers.ValidationError("Цель должна быть не меньше 1.")
        return value

    def _today_log(self, obj):
        # Используем предзагруженные логи (Prefetch to_attr) — без лишних запросов и БЕЗ записи в БД на чтении.
        if hasattr(obj, "today_logs"):
            return obj.today_logs[0] if obj.today_logs else None
        return obj.logs.filter(date=timezone.now().date()).first()

    def get_today_log(self, obj):
        log = self._today_log(obj)
        count = log.count if log else 0
        return {
            "id": log.id if log else None,
            "date": log.date if log else timezone.now().date(),
            "count": count,
            "status": compute_status(count, obj.target),
        }
