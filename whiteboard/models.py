from django.db import models
from django.utils import timezone
import uuid
class Room(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200, default="Untitled Room")
    created_at = models.DateTimeField(default=timezone.now)
    canvas_data = models.TextField(default='', blank=True)  # Current canvas state

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return f'/room/{self.id}/'


class Drawing(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='drawings')
    name = models.CharField(max_length=200, default="Untitled Drawing")
    data = models.TextField()  # JSON string of drawing data
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

