from django.shortcuts import render, redirect, get_object_or_404
from jobs.models import Job
from .forms import BidForm
from .models import Bid
from django.core.files.storage import FileSystemStorage

def place_bid(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    form = BidForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        bid = form.save(commit=False)
        bid.job = job
        bid.freelancer = request.user
        bid.save()
        return redirect('/jobs/')

    return render(request, 'place_bid.html', {'form': form, 'job': job})

from .models import Bid

def accept_bid(request, bid_id):

    bid = Bid.objects.get(id=bid_id)

    bid.status = 'accepted'
    bid.save()

    bid.job.status = 'active'
    bid.job.save()

    return redirect('/client-dashboard/')


def reject_bid(request, bid_id):

    bid = Bid.objects.get(id=bid_id)

    bid.status = 'rejected'
    bid.save()

    return redirect('/client-dashboard/')

def complete_job(request, bid_id):

    bid = Bid.objects.get(id=bid_id)

    if request.method == 'POST':

        uploaded_file = request.FILES.get(
            'completed_file'
        )

        if uploaded_file:

            bid.completed_file = uploaded_file

        bid.job.status = 'completed'
        bid.job.save()

        bid.save()

        return redirect('/my-jobs/')