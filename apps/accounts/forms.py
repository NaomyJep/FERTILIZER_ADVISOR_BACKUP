from django import forms
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.contrib.auth import authenticate, get_user_model, password_validation
from django.utils.translation import gettext_lazy as _
from django.utils.translation import gettext
from django.db import transaction

from apps.accounts.models import User
# from apps.companies.models import Company
# from apps.courses.models import Course
# from apps.departments.models import Department
# from apps.institutions.models import Institution
# from apps.students.models import Student    
# from apps.supervisors.models import Supervisor


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm password', widget=forms.PasswordInput)

    class Meta:
        model = User
        # fields = ('email',)
        fields = '__all__'

    def clean_email(self):
        email = self.cleaned_data.get('email')
        qs = User.objects.filter(email=email)
        if qs.exists():
            raise forms.ValidationError("email is taken")
        return email

    def clean_password2(self):
        # Check that the two password entries match
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2


class UserAdminCreationForm(forms.ModelForm):
    """A form for creating new users. Includes all the required
    fields, plus a repeated password.
    A form that creates a user, with no privileges, from the given username and
    password.
    """

    error_messages = {
        "password_mismatch": _("The two password fields didn’t match."),
    }
    password1 = forms.CharField(
        label=_("Password"),
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        help_text=password_validation.password_validators_help_text_html(),
    )
    password2 = forms.CharField(
        label=_("Password confirmation"),
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        strip=False,
        help_text=_("Enter the same password as before, for verification."),
    )

    class Meta:
        model = User
        fields = ('email',)

    def clean_password2(self):
        # Check that the two password entries match
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2

    def save(self, commit=True):
        # Save the provided password in hashed format
        user = super(UserAdminCreationForm, self).save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class UserAdminChangeForm(forms.ModelForm):
    """A form for updating users. Includes all the fields on
    the user, but replaces the password field with admin's
    password hash display field.
    """
    password = ReadOnlyPasswordHashField()

    class Meta:
        model = User
        fields = ('email', 'password', 'active', 'admin')

    def clean_password(self):
        # Regardless of what the user provides, return the initial value.
        # This is done here, rather than on the field, because the
        # field does not have access to the initial value
        return self.initial["password"]
    

ROLE_CHOICES = [
    ('Reviewer', 'Reviewer'),
    ('Tester', 'Tester'),
    ('Recommender', 'Recommender'),
    ('Issuer', 'Issuer'),
    ('Administrator', 'Administrator'),
]

class GeneralRegistrationForm(UserAdminCreationForm):
    role = forms.ChoiceField(choices=ROLE_CHOICES, required=True)
    # course = forms.ModelChoiceField(queryset=Course.objects.all(), required=False)
    # institution = forms.ModelChoiceField(queryset=Institution.objects.all(), required=False)
    # company_name = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ['email', 'password1', 'password2', 'role']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = self.cleaned_data['role']
        if commit:
            user.save()

            # Handle role-specific profile creation
            # TODO: Move to signals.py later
            # role = self.cleaned_data['role']
            # if role == 'Reviewer':
            #     Reviewer.objects.create(
            #         user=user,
            #         # course=self.cleaned_data['course'],
            #         # institution=self.cleaned_data['institution']
            #     )
            # elif role == 'Tester':
            #     Supervisor.objects.create(user=user)
            # elif role == 'Recommender':
            #     Recommender.objects.create(user=user)
            # elif role == 'Issuer':
            #     Issuer.objects.create(user=user)
            # elif role == 'Administrator':
            #     Administrator.objects.create(user=user)
        return user



class UserSearchForm(forms.Form):
    full_name = forms.CharField(required=False, label="Full Name")
    email = forms.EmailField(required=False, label="Email Address")
    phone = forms.CharField(required=False, label="Phone Number")


    role = forms.ChoiceField(
        choices=[("", "-- Select One --")] + list(ROLE_CHOICES),
        required=False,
        label="User Role"
    )

    publish = forms.BooleanField(required=False, label="Publish")