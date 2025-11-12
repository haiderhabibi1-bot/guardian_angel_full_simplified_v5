from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import CustomerRegistrationForm, LawyerRegistrationForm
from .models import LawyerProfile
def home(request):
    real_profiles = list(LawyerProfile.objects.filter(is_fake=False)) if LawyerProfile.objects.exists() else []
    real = [{'name': lp.user.get_full_name() or lp.user.username, 'specialty': lp.specialty or 'General', 'years': lp.years_practice or 0} for lp in real_profiles]
    built_in_fakes = [
        {'name':'Meghan Law', 'specialty':'Family law', 'years':8},
        {'name':'Omar Haddad', 'specialty':'Criminal law', 'years':12},
        {'name':'S. Tremblay', 'specialty':'Immigration', 'years':5},
    ]
    combined = real + built_in_fakes
    return render(request, 'home.html', {'lawyers': combined})
def register_customer(request):
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomerRegistrationForm()
    return render(request, 'register_customer.html', {'form': form})
def register_lawyer(request):
    if request.method == 'POST':
        form = LawyerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            specialty = form.cleaned_data.get('specialty','')
            years = form.cleaned_data.get('years_practice') or None
            LawyerProfile.objects.create(user=user, specialty=specialty, years_practice=years, is_fake=False)
            login(request, user)
            return redirect('home')
    else:
        form = LawyerRegistrationForm()
    return render(request, 'register_lawyer.html', {'form': form})
def simple_logout(request):
    logout(request)
    return redirect('home')
