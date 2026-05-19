from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Job
from .forms import JobForm

def all_jobs(request):
    jobs = Job.objects.all()
    return render(request, 'jobs.html', {'jobs': jobs})

@login_required
def create_job(request):
    form = JobForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        job = form.save(commit=False)
        job.client = request.user
        job.save()
        return redirect('/jobs/')

    return render(request, 'create_job.html', {'form': form})

def edit_job(request, job_id):

    job = Job.objects.get(id=job_id)

    form = JobForm(
        request.POST or None,
        instance=job
    )

    if form.is_valid():

        form.save()

        return redirect('/client-dashboard/')

    return render(
        request,
        'edit_job.html',
        {
            'form': form
        }
    )