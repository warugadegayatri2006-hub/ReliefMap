
from django.db import models
from django.conf import settings


class HelpRequest(models.Model):

    PRIORITY_CHOICES = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Completed', 'Completed'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='help_requests'
    )

    full_name = models.CharField(max_length=150)
    contact_number = models.CharField(max_length=20)
    category = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    people = models.PositiveIntegerField()
    urgency = models.CharField(max_length=20, choices=PRIORITY_CHOICES)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.category}"


class Resource(models.Model):

    RESOURCE_TYPES = [
        ('Food', 'Food'),
        ('Water', 'Water'),
        ('Medical', 'Medical'),
        ('Clothing', 'Clothing'),
        ('Shelter', 'Shelter'),
        ('Rescue Equipment', 'Rescue Equipment'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=150)
    resource_type = models.CharField(
        max_length=50,
        choices=RESOURCE_TYPES
    )
    quantity = models.PositiveIntegerField()
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Volunteer(models.Model):

    AVAILABILITY_CHOICES = [
        ('Available', 'Available'),
        ('Unavailable', 'Unavailable'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='volunteer_registrations'
    )

    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    skills = models.CharField(max_length=250)
    location = models.CharField(max_length=200)
    availability = models.CharField(
        max_length=20,
        choices=AVAILABILITY_CHOICES,
        default='Available'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class ContactMessage(models.Model):

    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject
