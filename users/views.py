from django.contrib import messages
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from .forms import RegisterForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)

            # ✅ Success message
            messages.success(request, "Registration successful! You can now login.")

            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})
