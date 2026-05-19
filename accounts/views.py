from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .models import Profile
from django.contrib.auth.models import User

from .forms import RegisterForm, ProfileForm

from jobs.models import Job
from bidding.models import Bid
from reviews.models import Review

from .models import Notification


def home(request):

    return render(
        request,
        'home.html'
    )


def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        profile_form = ProfileForm(request.POST)

        if form.is_valid() and profile_form.is_valid():

            user = form.save(commit=False)

            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            profile = profile_form.save(commit=False)

            profile.user = user

            profile.save()

            login(request, user)

            return redirect('/')

    else:

        form = RegisterForm()

        profile_form = ProfileForm()

    return render(
        request,
        'register.html',
        {
            'form': form,
            'profile_form': profile_form
        }
    )


def user_login(request):

    form = AuthenticationForm(
        data=request.POST or None
    )

    if request.method == 'POST' and form.is_valid():

        user = form.get_user()

        login(request, user)

        if user.profile.role == 'client':

            return redirect(
                '/client-dashboard/'
            )

        elif user.profile.role == 'freelancer':

            return redirect(
                '/freelancer-dashboard/'
            )

        else:

            return redirect('/')

    return render(
        request,
        'login.html',
        {
            'form': form
        }
    )


def user_logout(request):

    logout(request)

    return redirect('/')


def client_dashboard(request):

    jobs = Job.objects.filter(
        client=request.user
    )

    total_bids = Bid.objects.filter(
        job__client=request.user
    ).count()

    active_jobs = Job.objects.filter(
        client=request.user,
        status='active'
    ).count()

    completed_jobs = Job.objects.filter(
        client=request.user,
        status='completed'
    ).count()

    job_bids = []

    for job in jobs:

        bids = Bid.objects.filter(
            job=job
        ).exclude(
            status='rejected'
        )

        job_bids.append({
            'job': job,
            'bids': bids
        })

    return render(
        request,
        'client_dashboard.html',
        {
            'job_bids': job_bids,
            'total_bids': total_bids,
            'active_jobs': active_jobs,
            'completed_jobs': completed_jobs,
        }
    )


def freelancer_dashboard(request):

    jobs = Job.objects.filter(
        status='open'
    )

    accepted_jobs = Bid.objects.filter(
        freelancer=request.user,
        status='accepted'
    )

    rejected_jobs = Bid.objects.filter(
        freelancer=request.user,
        status='rejected'
    )

    pending_jobs = Bid.objects.filter(
        freelancer=request.user,
        status='pending'
    )

    completed_jobs = Job.objects.filter(
        status='completed'
    )

    reviews = Review.objects.filter(
        freelancer=request.user
    )

    total_rating = 0

    for review in reviews:

        total_rating += review.rating

    average_rating = 0

    if reviews.count() > 0:

        average_rating = round(
            total_rating / reviews.count(),
            1
        )

    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')
    
    total_earnings = 0

    for bid in accepted_jobs:

     total_earnings += bid.amount

    return render(
        request,
        'freelancer_dashboard.html',
        {
            'jobs': jobs,
            'accepted_jobs': accepted_jobs,
            'rejected_jobs': rejected_jobs,
            'pending_jobs': pending_jobs,
            'completed_jobs': completed_jobs,
            'average_rating': average_rating,
            'notifications': notifications,
            'total_earnings': total_earnings,
        }
    )


def reports(request):

    accepted = Bid.objects.filter(
        freelancer=request.user,
        status='accepted'
    ).count()

    rejected = Bid.objects.filter(
        freelancer=request.user,
        status='rejected'
    ).count()

    pending = Bid.objects.filter(
        freelancer=request.user,
        status='pending'
    ).count()

    completed = Job.objects.filter(
        status='completed'
    ).count()

    return render(
        request,
        'reports.html',
        {
            'accepted': accepted,
            'rejected': rejected,
            'pending': pending,
            'completed': completed,
        }
    )
    
def find_work(request):

    jobs = Job.objects.filter(
        status='open'
    ).exclude(
        client=request.user
    )

    return render(
        request,
        'find_work.html',
        {
            'jobs': jobs
        }
    )
    
def my_jobs(request):

    accepted_jobs = Bid.objects.filter(
        freelancer=request.user,
        status='accepted'
    )

    pending_jobs = Bid.objects.filter(
        freelancer=request.user,
        status='pending'
    )

    rejected_jobs = Bid.objects.filter(
        freelancer=request.user,
        status='rejected'
    )

    return render(
        request,
        'my_jobs.html',
        {
            'accepted_jobs': accepted_jobs,
            'pending_jobs': pending_jobs,
            'rejected_jobs': rejected_jobs,
        }
    )
    
def find_talent(request):

    profiles = Profile.objects.all()

    return render(
        request,
        'find_talent.html',
        {
            'profiles': profiles
        }
    )
    
def choose_role(request):

    return render(
        request,
        'choose_role.html')
    
def register_client(request):

    return register_user(request, 'client')


def register_freelancer(request):

    return register_user(request, 'freelancer')


def register_user(request, role):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        skills = request.POST.get('skills', '')
        bio = request.POST.get('bio', '')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Profile.objects.create(
            user=user,
            role=role,
            skills=skills,
            bio=bio
        )

        login(request, user)

        if role == 'client':
            return redirect('/client-dashboard/')

        return redirect('/freelancer-dashboard/')

    return render(
        request,
        'register_form.html',
        {
            'role': role
        }
    )