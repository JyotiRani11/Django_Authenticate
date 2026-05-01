from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout,authenticate

# REGISTER
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')   # ✅ redirect use karo
    else:
        initial_data = {
            'username': '','password1': '','password2': '',}
        form = UserCreationForm (initial=initial_data)

    return render(request, 'register.html', {'form': form})


# LOGIN
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')   # ✅ redirect use karo
    else:
        initial_data = {
            'username': '','password':''}
        form = UserCreationForm (initial=initial_data)

    return render(request, 'login.html', {'form': form})


# DASHBOARD
def dashboard_view(request):
    return render(request,  'dashboard.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')