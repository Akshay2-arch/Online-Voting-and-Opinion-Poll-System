from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .models import Election


@login_required
def create_election(request):

    if request.user.profile.role != 'OFFICER':
        return HttpResponseForbidden(
            "Only Election Officers can create elections."
        )

    if request.method == 'POST':

        title = request.POST.get('title')
        description = request.POST.get('description')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')

        Election.objects.create(
            title=title,
            description=description,
            start_date=start_date,
            end_date=end_date,
            created_by=request.user
        )

        return redirect('election_list')

    return render(request, 'create_election.html')

#Add election list view

@login_required
def election_list(request):

    elections = Election.objects.filter(is_active=True)

    return render(
        request,
        'election_list.html',
        {'elections': elections}
    )