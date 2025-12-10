from PIL import Image
from django.conf import settings
from django.contrib.auth.models import User
from django.db import models
from django.core.validators import RegexValidator

User._meta.get_field('email')._unique = True


# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='default.jpg', upload_to='profile_pics')
    
    # Indian Identity Documents
    aadhaar = models.CharField(
        max_length=12,
        unique=False,  # Will be made unique after data migration
        validators=[RegexValidator(regex=r'^[0-9]{12}$', message='Aadhaar must be exactly 12 digits')],
        default=settings.GLOBAL_SETTINGS.get('default_value'),
        help_text='12-digit Aadhaar number (UIDAI)'
    )
    voter_id = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        validators=[RegexValidator(regex=r'^[A-Z]{3}[0-9]{7}$', message='Voter ID format: 3 letters + 7 digits')],
        help_text='Optional EPIC Voter ID'
    )
    document_issuer = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        default=settings.GLOBAL_SETTINGS.get('default_value'),
        help_text='Document issuing authority'
    )
    
    # Address Fields
    address_1 = models.CharField(max_length=255, default=settings.GLOBAL_SETTINGS.get('default_value'))
    address_2 = models.CharField(max_length=255, blank=True, null=True, default=settings.GLOBAL_SETTINGS.get('default_value'))
    city = models.CharField(max_length=100, default=settings.GLOBAL_SETTINGS.get('default_value'))
    state = models.CharField(max_length=100, default=settings.GLOBAL_SETTINGS.get('default_value'))
    pin_code = models.CharField(
        max_length=6,
        validators=[RegexValidator(regex=r'^[0-9]{6}$', message='PIN code must be exactly 6 digits')],
        default=settings.GLOBAL_SETTINGS.get('default_value'),
        help_text='6-digit PIN code'
    )

    def __str__(self):
        return f'{self.user.username} Profile'

    def save(self, force_insert=False, force_update=False, using=None, update_fields=None):
        super().save(force_insert, force_update, using, update_fields)

        img = Image.open(self.image.path)

        if img.height > 300 or img.width > 300:
            output_size = (300, 300)
            img.thumbnail(output_size)
            img.save(self.image.path)
