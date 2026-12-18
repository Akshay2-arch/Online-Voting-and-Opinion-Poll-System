
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout            #session authentication,session termination against invalid login attempts and unauthorized access
from django.contrib.auth.forms import AuthenticationForm #secure authentication against invalid login attempts
from django.contrib.auth import authenticate
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required  #ensures measuring access control against unauthenticated users accessing protected pages
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required, user_passes_test

from django.contrib import messages

from .models import Vote
from voting.models import Candidate
#create registration, login, logout, and dashboard views for user authentication and authorization
def home(request):
    return render(request, 'home.html')


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # Django superuser
            if user.is_superuser:
                return redirect('/admin/')

            # Application officer
            if hasattr(user, 'profile') and user.profile.role == 'OFFICER':
                return redirect('officer_dashboard')

            # Normal voter
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')



@login_required
def dashboard(request):
    return render(request, 'dashboard.html')



# Check whether the logged-in user is an Election Officer
def is_officer(user):
    return (
        user.is_staff
        or user.is_superuser
        or (hasattr(user, 'profile') and user.profile.role == 'OFFICER')
    )


# Officer dashboard - RBAC protected

@login_required
@user_passes_test(is_officer)
def officer_dashboard(request):
    return render(request, 'officer_dashboard.html')




@login_required
def vote_view(request):

    # Check whether the voter has already voted
    if Vote.objects.filter(voter=request.user).exists():
        messages.warning(request, "You have already voted.")
        return redirect('dashboard')

    candidates = Candidate.objects.all()

    if request.method == 'POST':

        candidate_id = request.POST.get('candidate')

        try:
            candidate = Candidate.objects.get(id=candidate_id)
        except Candidate.DoesNotExist:
            messages.error(request, "Invalid candidate.")
            return redirect('vote')

        Vote.objects.create(
            voter=request.user,
            candidate=candidate
        )

        messages.success(request, "Your vote has been successfully submitted.")

        return redirect('dashboard')

    return render(
        request,
        'vote.html',
        {'candidates': candidates}
    )




