
from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms

from .models import HelpRequest, Resource, Volunteer, ContactMessage


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        fields = ('username', 'email')



def home(request):
    context = {
        'total_requests': HelpRequest.objects.count(),
        'total_volunteers': Volunteer.objects.count(),
        'total_resources': Resource.objects.count(),
    }

    return render(request, 'relief/home.html', context)


def disaster_map(request):
    return render(request, 'relief/map.html')


def help_requests(request):
    if request.method == 'POST':
        HelpRequest.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=request.POST.get('full_name'),
            contact_number=request.POST.get('contact_number'),
            category=request.POST.get('category'),
            location=request.POST.get('location'),
            people=request.POST.get('people'),
            urgency=request.POST.get('urgency'),
            description=request.POST.get('description')
        )
        return redirect('requests')

    all_requests = HelpRequest.objects.all().order_by('-created_at')

    return render(
        request,
        'relief/requests.html',
        {'all_requests': all_requests}
    )


def resources(request):
    all_resources = Resource.objects.all().order_by('-created_at')

    return render(
        request,
        'relief/resources.html',
        {'all_resources': all_resources}
    )


def volunteer(request):
    if request.method == 'POST':
        Volunteer.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            skills=request.POST.get('skills'),
            location=request.POST.get('location')
        )
        return redirect('volunteer')

    all_volunteers = Volunteer.objects.all().order_by('-created_at')

    return render(
        request,
        'relief/volunteer.html',
        {'all_volunteers': all_volunteers}
    )


@login_required(login_url='login')
def profile(request):
    user_requests = HelpRequest.objects.filter(
        user=request.user
    ).order_by('-created_at')

    user_volunteer_registrations = Volunteer.objects.filter(
        user=request.user
    ).order_by('-created_at')

    context = {
        'user_requests': user_requests,
        'user_volunteer_registrations': user_volunteer_registrations,
    }

    return render(request, 'relief/profile.html', context)


def register_user(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('profile')
    else:
        form = CustomUserCreationForm()

    return render(request, 'relief/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('profile')
    else:
        form = AuthenticationForm()

    return render(request, 'relief/login.html', {'form': form})


def user_logout(request):
    if request.method == 'POST':
        auth_logout(request)

    return redirect('login')


def about(request):
    return render(request, 'relief/about.html')


def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message')
        )
        return redirect('/contact/?sent=1')

    return render(request, 'relief/contact.html')


@user_passes_test(
    lambda user: user.is_superuser,
    login_url='login'
)
def dashboard(request):
    total_requests = HelpRequest.objects.count()

    pending_requests = HelpRequest.objects.filter(
        status='Pending'
    ).count()

    approved_requests = HelpRequest.objects.filter(
        status='Approved'
    ).count()

    completed_requests = HelpRequest.objects.filter(
        status='Completed'
    ).count()

    total_resources = Resource.objects.count()
    total_volunteers = Volunteer.objects.count()
    total_contact_messages = ContactMessage.objects.count()

    recent_requests = HelpRequest.objects.order_by(
        '-created_at'
    )[:5]

    recent_volunteers = Volunteer.objects.order_by(
        '-created_at'
    )[:5]

    recent_messages = ContactMessage.objects.order_by(
        '-created_at'
    )[:5]

    context = {
        'total_requests': total_requests,
        'pending_requests': pending_requests,
        'approved_requests': approved_requests,
        'completed_requests': completed_requests,
        'total_resources': total_resources,
        'total_volunteers': total_volunteers,
        'total_contact_messages': total_contact_messages,
        'recent_requests': recent_requests,
        'recent_volunteers': recent_volunteers,
        'recent_messages': recent_messages,
    }

    return render(request, 'relief/dashboard.html', context)
