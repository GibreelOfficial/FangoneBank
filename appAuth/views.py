from django.shortcuts import redirect
from django.contrib.auth import login, get_user_model
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .forms import SignUpForm

User = get_user_model()

class AuthView(CreateView):
    form_class = SignUpForm
    template_name = 'auth/signup.html'
    success_url = reverse_lazy('auth_register')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.success_url)