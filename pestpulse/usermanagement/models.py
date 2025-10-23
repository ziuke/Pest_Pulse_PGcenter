from django.db import models

# Create your models here.
# models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

USER_TYPE_CHOICES = (
    ('farmer', 'Farmer'),
    ('expert', 'Expert in Agriculture'),
    ('shopkeeper', 'Shopkeeper'),
    ('admin', 'Admin'),
)

class Register(AbstractUser):
    # username, email, password, is_superuser, etc. inherited from AbstractUser
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='farmer')

    # common fields for all users
    phone = models.CharField(max_length=15, blank=True, null=True)


class FarmerProfile(models.Model):
    user = models.OneToOneField(Register, on_delete=models.CASCADE)
    farm_name = models.CharField(max_length=255)
    farm_location = models.CharField(max_length=255)
    crop_type = models.CharField(max_length=255)
    experience = models.PositiveIntegerField(null=True, blank=True, help_text="Years of experience")
    contact = models.CharField(max_length=15, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)


class ExpertProfile(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )
    EXPERTISE_CHOICES = [
        ('plant_disease', 'Plant Disease'),
        ('soil_science', 'Soil Science'),
        ('agronomy', 'Agronomy'),
        ('entomology', 'Entomology'),
        ('horticulture', 'Horticulture'),
        ('pest_control', 'pest_control'),
        ('other', 'Other'),
    ]

    user = models.OneToOneField(Register, on_delete=models.CASCADE)
    expertise_area = models.CharField(max_length=255, choices=EXPERTISE_CHOICES)
    years_of_experience = models.IntegerField()
    qualification = models.CharField(max_length=200, null=True)
    current_job = models.CharField(max_length=200, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    contact = models.CharField(max_length=15, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)


    def __str__(self):
        return f"{self.user.username} - {self.expertise_area}"


class ShopkeeperProfile(models.Model):
    user = models.OneToOneField(Register, on_delete=models.CASCADE)
    shop_name = models.CharField(max_length=255)
    shop_location = models.CharField(max_length=255)
    contact = models.CharField(max_length=15, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)





from django.db import models
from django.contrib.auth.models import User
from django.conf import settings 

class Message(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username}: {self.content[:20]}"


from django.db import models

class Pest(models.Model):
    PEST_TYPE_CHOICES = [
        ('insect', 'Insect'),
        ('fungus', 'Fungus'),
        ('bacteria', 'Bacteria'),
        ('virus', 'Virus'),
        ('weed', 'Weed'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100, null=True)
    description = models.TextField(null=True)
    pest_type = models.CharField(max_length=20, choices=PEST_TYPE_CHOICES, null=True)
    symptoms = models.TextField(null=True)
    affected_crops = models.TextField(null=True)
    mode_of_attack = models.TextField(null=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True)
    def __str__(self):
        return self.name



from django.db import models
from django.conf import settings

class Weed(models.Model):
    PEST_TYPE_CHOICES = [
        ('insect', 'Insect'),
        ('fungus', 'Fungus'),
        ('bacteria', 'Bacteria'),
        ('virus', 'Virus'),
        ('weed', 'Weed'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100, null=True)
    description = models.TextField(null=True)
    pest_type = models.CharField(max_length=20, choices=PEST_TYPE_CHOICES, default='weed', null=True)
    symptoms = models.TextField(null=True)
    affected_crops = models.TextField(null=True)
    growth_period = models.CharField(max_length=100, null=True)
    control_method = models.TextField(null=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Added By", null=True)

    def __str__(self):
        return self.name



from django.db import models
from django.conf import settings

class Message(models.Model):
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_messages', null=True)
    receiver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='received_messages', null=True)
    content = models.TextField(null=True)
    timestamp = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.sender} -> {self.receiver}: {self.content[:20]}"


from django.db import models

class Product(models.Model):
    QUANTITY_TYPE_CHOICES = [
        ('kg', 'Kilogram'),
        ('piece', 'Per Piece'),
    ]

    name = models.CharField(max_length=100, null=True)
    description = models.TextField(null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    available = models.BooleanField(default=True, null=True)
    quantity = models.FloatField(null=True)
    quantity_type = models.CharField(max_length=10, choices=QUANTITY_TYPE_CHOICES, null=True)
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    shopkeeper = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='products', null=True)



    def __str__(self):
        return self.name


from django.conf import settings
from django.db import models

class Enquiry(models.Model):
    product = models.ForeignKey('Product', on_delete=models.CASCADE, null=True)
    farmer = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='farmer_enquiries', on_delete=models.CASCADE, null=True)
    shopkeeper = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='shopkeeper_enquiries', on_delete=models.CASCADE, null=True)
    message = models.TextField(null=True)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE)  # for replies
    sent_at = models.DateTimeField(auto_now_add=True, null=True)
    sender = models.ForeignKey(  # NEW: tracks the actual sender of each message
        settings.AUTH_USER_MODEL,
        related_name='sent_enquiries',
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    def __str__(self):
        return f"Enquiry from {self.farmer.username} to {self.shopkeeper.username} about {self.product.name}"



class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True)
    shopkeeper = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, related_name='orders_sold')  # seller info
    quantity = models.PositiveIntegerField(null=True)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, null=True)
    order_date = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"Order #{self.id} by {self.buyer.username} for {self.product.name}"