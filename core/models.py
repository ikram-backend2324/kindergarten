from django.db import models


class Group(models.Model):
    name = models.CharField(max_length=100)
    age_range = models.CharField(max_length=50)  # e.g. "3-4 years"
    capacity = models.PositiveIntegerField(default=20)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def member_count(self):
        return self.children.count()


class Staff(models.Model):
    ROLE_CHOICES = [
        ('teacher', 'Teacher'),
        ('assistant', 'Assistant'),
        ('nurse', 'Nurse'),
        ('cook', 'Cook'),
        ('director', 'Director'),
        ('security', 'Security'),
    ]
    full_name = models.CharField(max_length=150)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    photo = models.ImageField(upload_to='staff/', blank=True, null=True)
    joined_date = models.DateField(blank=True, null=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.role})"


class Child(models.Model):
    full_name = models.CharField(max_length=150)
    birth_date = models.DateField()
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, related_name='children')
    parent_name = models.CharField(max_length=150)
    parent_phone = models.CharField(max_length=20)
    parent_email = models.EmailField(blank=True)
    photo = models.ImageField(upload_to='children/', blank=True, null=True)
    address = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    enrolled_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name

    @property
    def age(self):
        from datetime import date
        today = date.today()
        b = self.birth_date
        return today.year - b.year - ((today.month, today.day) < (b.month, b.day))


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('sick', 'Sick'),
        ('vacation', 'Vacation'),
    ]
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='present')
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        unique_together = ('child', 'date')

    def __str__(self):
        return f"{self.child.full_name} - {self.date} - {self.status}"


class Announcement(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    author = models.CharField(max_length=100, default='Administration')
    is_pinned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_pinned', '-created_at']

    def __str__(self):
        return self.title


class Menu(models.Model):
    DAY_CHOICES = [
        (1, 'Monday'),
        (2, 'Tuesday'),
        (3, 'Wednesday'),
        (4, 'Thursday'),
        (5, 'Friday'),
    ]
    day = models.IntegerField(choices=DAY_CHOICES, unique=True)
    breakfast = models.CharField(max_length=255)
    lunch = models.CharField(max_length=255)
    snack = models.CharField(max_length=255)
    dinner = models.CharField(max_length=255, blank=True)
    week_note = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['day']

    def __str__(self):
        return f"{self.get_day_display()} Menu"
