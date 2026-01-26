from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.utils import timezone
from django.conf import settings

#USER ROLES EASY TO EXPAND
class UserRole(models.TextChoices):
    """Data structure for user roles"""
    CUSTOMER = "customer", "Customer"
    ADMIN = "admin", "Admin"
    VENDOR = "vendor", "Vendor"
    GUEST = 'guest', "Guest"

#CUSTOM USER MANAGER
class UserManager(BaseUserManager):
    """Custom manager for User model allowing email-based authentication"""
    
    def create_user(self, email, password=None, **extra_fields):
        """Create and save a regular user with email and password"""
        if not email:
            raise ValueError("Email is required")
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        """Create and save a superuser with email and password"""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", UserRole.ADMIN)
        
        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True")
        
        return self.create_user(email, password, **extra_fields)

# USER MODEL
class User(AbstractBaseUser):
    """Custom User model using email for authentication"""
    
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=255)
    role = models.CharField(
        max_length=20,
        choices=UserRole.choices,
        default=UserRole.CUSTOMER
    )
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    objects = UserManager()
    
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]
    
    class Meta:
        ordering = ["-created_at"]
    
    def __str__(self):
        return self.email
    
    def login(self):
        """Record last login"""
        self.last_login = timezone.now()
        self.save(update_fields=["last_login"])
    
    def logout(self):
        """Logout handler placeholder"""
        pass

    def has_perm(self, perm, obj = None):
        return True 
    
    def has_module_perms(self, app_label):
        return True 
    
#USER PROFILE
class Profile(models.Model):
    """Extra user info like photo"""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    photo = models.ImageField(upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Profile of {self.user.email}"
