from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


def compute_status(count, target):
    """Статус дня относительно цели привычки. Используется и моделью, и сериализатором."""
    if count <= 0:
        return "missed"
    if count >= target:
        return "done"
    return "in-progress"


class Habit(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="habits")
    title = models.CharField(max_length=255)
    target = models.PositiveIntegerField(default=1)  # дневная цель (сколько раз выполнить)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return self.title


class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name="logs")
    date = models.DateField()
    count = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("habit", "date")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.habit.title} — {self.date}: {self.count}"

    @property
    def status(self):
        return compute_status(self.count, self.habit.target)
