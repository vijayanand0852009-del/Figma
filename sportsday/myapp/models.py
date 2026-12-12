from django.db import models


class Registration(models.Model):
    """Stores a student's Sports Day event registration."""

    EVENT_CHOICES = [
        ('CRICKET', 'Cricket'),
        ('VOLLEY BALL', 'Volley Ball'),
        ('BASKET BALL', 'Basket Ball'),
        ('FOOTBALL', 'Football'),
        ('RELAY', 'Relay'),
    ]

    name = models.CharField(max_length=120)
    reg_no = models.CharField(max_length=40)
    mobile_no = models.CharField(max_length=20)
    age = models.PositiveIntegerField()
    dept = models.CharField(max_length=50)
    event = models.CharField(max_length=40, choices=EVENT_CHOICES, default='CRICKET')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f"{self.name} ({self.reg_no}) - {self.event}"
