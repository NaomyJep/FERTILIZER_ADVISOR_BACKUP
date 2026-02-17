from django.http import HttpResponseRedirect
from django.views import View
from django.shortcuts import get_object_or_404, render
from django.views.generic.edit import CreateView
from django.urls import reverse, reverse_lazy

from django.shortcuts import render, redirect

from apps.accounts.models import User

from .forms import (
        GeneralRegistrationForm,
        RegisterForm,
        UserSearchForm,
#      StudentRegistrationForm, 
#      SupervisorRegistrationForm, 
#      InstitutionRegistrationForm,
      )
from django.contrib.auth import login,logout
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
# from .forms import GeneralRegistrationForm

class HomeView(View):
	
	def get(self, request, *args, **kwargs):
		return render(request, 'accounts/list.html')
	

class SignUpView(CreateView):
    # form_class = UserAdminCreationForm
    form_class = RegisterForm
    success_url = reverse_lazy('login')
    template_name = 'accounts/signup.html'
	

class LogoutView(View):
	
	def post(self, request, *args, **kwargs):
          logout(request)
          return HttpResponseRedirect(reverse('core:home'))
        #   return render(request, template_name="accounts/logged_out.html")
		

class UserListView(View):

    template_name = 'accounts/list.html'

    def get(self, request, *args, **kwargs):
        users = User.objects.all()
        print(f"users: {users}")
        context={
            "object_list": User.objects.all()
        }
        return render(request, template_name=self.template_name, context=context)
    

class UserDetailView(View):

    template_name = 'accounts/detail.html'

    def get_object(self):
        """Get the User Instance from the list of accounts"""
        pk = self.kwargs.get('pk')
        print("detail pk: ", pk)
        obj = None

        if pk is not None:
            obj = get_object_or_404(User, pk=pk)

        return obj

    def get(self, request, *args, **kwargs):
        user_instance = self.get_object()
        if user_instance is not None:
            context = {
                "object": user_instance
            }
        return render(request, template_name=self.template_name, context=context)


class GeneralRegistrationView(FormView):
    template_name = 'accounts/register.html'
    form_class = GeneralRegistrationForm
    success_url = reverse_lazy('login')  # Redirect after successful registration

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    

# @method_decorator([login_required, superuser_required], name='dispatch') # only admin has the power to create an user
class UserCreateView(View):

    form_class = GeneralRegistrationForm
    template_name='accounts/create.html'

    def get(self, request, *args, **kwargs):
        form = GeneralRegistrationForm()
        context={
            'form': form
        }
        return render(request, template_name=self.template_name, context=context)

    def post(self, request, *args, **kwargs):
        form = GeneralRegistrationForm(request.POST, request.FILES)
        if form.is_valid:
            print("form valid")
            form.save()
            return HttpResponseRedirect(reverse('accounts:list'))
        else:
            print("form not valid")
            print("Errors: ", form.errors)

        context={
            'form': form
        }
        return render(request, template_name=self.template_name, context=context)


class UserSearchView(
    # LoginRequiredMixin,
    # PermissionRequiredMixin,
    FormView
):
    template_name = "accounts/search.html"
    form_class = UserSearchForm
    # permission_required = "accounts.view_user"

    def form_valid(self, form):
        self.request.session["user_search"] = form.cleaned_data
        return redirect("accounts:search_results")
    
from django.views.generic import ListView
from django.db.models import Q

class UserSearchResultsView(
    # LoginRequiredMixin,
    # PermissionRequiredMixin,
    ListView
):
    template_name = "accounts/user_search_results.html"
    context_object_name = "users"
    permission_required = "accounts.view_user"

    def get_queryset(self):
        data = self.request.session.get("user_search", {})
        qs = User.objects.select_related("laboratory")

        if data.get("full_name"):
            qs = qs.filter(
                Q(first_name__icontains=data["full_name"]) |
                Q(last_name__icontains=data["full_name"])
            )

        if data.get("email"):
            qs = qs.filter(email__icontains=data["email"])

        if data.get("phone"):
            qs = qs.filter(phone_number__icontains=data["phone"])

        if data.get("laboratory"):
            qs = qs.filter(laboratory=data["laboratory"])

        if data.get("role"):
            qs = qs.filter(role=data["role"])

        if data.get("publish"):
            qs = qs.filter(is_active=True)

        return qs