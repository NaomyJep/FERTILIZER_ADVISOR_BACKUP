from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import (
    BaseUserManager, AbstractBaseUser
)

Farmer = "Farmer"
ADMIN = "Admin"

ROLES = [
    (ADMIN, 'Admin'),
] # no need to introduce the admin role here as you can refer to it via "if user.superuser"


class UserManager(BaseUserManager):
    def create_user(self, email, password=None):
        """
        Creates and saves a User with the given email and password.
        """
        if not email:
            raise ValueError('Users must have an email address')

        user = self.model(
            email=self.normalize_email(email),
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_staffuser(self, email, password):
        """
        Creates and saves a staff user with the given email and password.
        """
        user = self.create_user(
            email,
            password=password,
        )
        user.staff = True
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password):
        """
        Creates and saves a superuser with the given email and password.
        """
        user = self.create_user(
            email,
            password=password,
        )
        user.staff = True
        user.admin = True
        user.save(using=self._db)
        return user
    

class User(AbstractBaseUser):
    """
    password, last_login and is_active are fields inherited from AbstractBaseUser, so no need to include them here
    """
    MALE = "Male"
    FEMALE = "Female"

    GENDER = [
        (MALE, "Male"),
        (FEMALE, "Female"),
    ] 

    email = models.EmailField(
        verbose_name='email address',
        max_length=255,
        unique=True,
        error_messages={
            "unique": _("A user with that email already exists."),
        },
    )
    active = models.BooleanField(default=True)
    staff = models.BooleanField(default=False) # a admin user; non super-user
    admin = models.BooleanField(default=False) # a superuser
    # notice the absence of a "Password field", that's built in.

    # CUSTOM FIELDS (i.e. not Default)
    first_name      = models.CharField(_("first name"), max_length=150, blank=True) # in abstractUser
    middle_name     = models.CharField(_("middle name"), max_length=150, blank=True,null=True)  # in abstractUser
    surname         = models.CharField(_("surname"), max_length=100, blank=True, null=True)
    role            = models.CharField(max_length=15, choices=ROLES, default="Farmer")
    image           = models.ImageField(upload_to="user_pics", null=True, blank=True)

    staff_number    = models.CharField(_("staff number"), max_length=150, blank=True, null=True)
    id_number       = models.CharField(_("id number"), max_length=150, blank=True, null=True)
    gender          = models.CharField(_("gender"), max_length=15, choices=GENDER, blank=True, null=True)
    job_role        = models.CharField(_("job role"), max_length=150, blank=True, null=True)
    phone           = models.CharField(_("phone number"), max_length=150, blank=True, null=True)
    address         = models.CharField(_("address"), max_length=150, blank=True, null=True)
    postal_address  = models.CharField(_("postal address"), max_length=150, blank=True, null=True)
    town            = models.CharField(_("town"), max_length=150, blank=True, null=True)
    country         = models.CharField(_("country"), max_length=150, blank=True, null=True)
    bio             = models.TextField(_("bio"), blank=True, null=True)

    created_at      = models.DateTimeField(auto_now_add=True)
    updated_at      = models.DateTimeField(auto_now=True)


    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = [] # Email & Password are required by default.

    objects = UserManager()

    def get_full_name(self):
        # The user is identified by their email address
        return self.email

    def get_short_name(self):
        # The user is identified by their email address
        return self.email

    def __str__(self):              # __unicode__ on Python 2
        return self.email

    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True

    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True

    @property
    def is_staff(self):
        "Is the user a member of staff?"
        return self.staff

    @property
    def is_admin(self):
        "Is the user a admin member?"
        return self.admin

    @property
    def is_active(self):
        "Is the user active?"
        return self.active