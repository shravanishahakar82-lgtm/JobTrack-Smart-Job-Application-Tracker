from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.utils import timezone

from .models import Job
from .forms import JobForm


# ==========================================
# DASHBOARD VIEW
# ==========================================

@login_required
def dashboard(request):

    user_jobs = Job.objects.filter(user=request.user)

    # ==========================================
    # DASHBOARD CHART ANALYTICS
    # ==========================================

    # 1. APPLICATION STATUS DISTRIBUTION

    status_data = (
        user_jobs.values('status')
        .annotate(total=Count('id'))
        .order_by('status')
    )

    status_labels = [
        dict(Job.STATUS_CHOICES).get(
            item['status'],
            item['status']
        )
        for item in status_data
    ]

    status_values = [
        item['total'] for item in status_data
    ]


    # 2. JOB TYPE DISTRIBUTION

    job_type_data = (
        user_jobs.values('job_type')
        .annotate(total=Count('id'))
        .order_by('job_type')
    )

    job_type_labels = [
        dict(Job.JOB_TYPE_CHOICES).get(
            item['job_type'],
            item['job_type']
        )
        for item in job_type_data
    ]

    job_type_values = [
        item['total'] for item in job_type_data
    ]


    # 3. MONTHLY APPLICATION TREND - LAST 6 MONTHS

    today = timezone.localdate()

    monthly_labels = []
    monthly_values = []

    for i in range(5, -1, -1):

        month_number = today.month - i
        year = today.year

        while month_number <= 0:
            month_number += 12
            year -= 1

        monthly_labels.append(
            timezone.datetime(
                year,
                month_number,
                1
            ).strftime('%b %Y')
        )

        count = user_jobs.filter(
            applied_date__year=year,
            applied_date__month=month_number
        ).count()

        monthly_values.append(count)


    # ==========================================
    # SEARCH
    # ==========================================

    search_query = request.GET.get('search', '').strip()

    jobs = user_jobs

    if search_query:
        jobs = jobs.filter(
            Q(company_name__icontains=search_query) |
            Q(job_role__icontains=search_query) |
            Q(location__icontains=search_query)
        )


    # ==========================================
    # FILTER BY STATUS
    # ==========================================

    selected_status = request.GET.get('status', '')

    if selected_status:
        jobs = jobs.filter(status=selected_status)


    # ==========================================
    # FILTER BY JOB TYPE
    # ==========================================

    selected_job_type = request.GET.get('job_type', '')

    if selected_job_type:
        jobs = jobs.filter(job_type=selected_job_type)


    # ==========================================
    # ORDER APPLICATIONS
    # ==========================================

    jobs = jobs.order_by('-applied_date', '-id')


    # ==========================================
    # PAGINATION: 5 APPLICATIONS PER PAGE
    # ==========================================

    paginator = Paginator(jobs, 5)

    page_number = request.GET.get('page')

    jobs = paginator.get_page(page_number)


    # ==========================================
    # PRESERVE SEARCH AND FILTER PARAMETERS
    # ==========================================

    query_params = request.GET.copy()
    query_params.pop('page', None)

    query_string = query_params.urlencode()


    # ==========================================
    # DASHBOARD STATISTICS
    # ==========================================

    context = {

        'jobs': jobs,

        'total_jobs': user_jobs.count(),

        'wishlist': user_jobs.filter(
            status='Wishlist'
        ).count(),

        'applied': user_jobs.filter(
            status='Applied'
        ).count(),

        'pending': user_jobs.filter(
            status='Pending'
        ).count(),

        'online_assessment': user_jobs.filter(
            status='Online Assessment'
        ).count(),

        'interviews': user_jobs.filter(
            status='Interview'
        ).count(),

        'selected': user_jobs.filter(
            status='Selected'
        ).count(),

        'rejected': user_jobs.filter(
            status='Rejected'
        ).count(),

        'withdrawn': user_jobs.filter(
            status='Withdrawn'
        ).count(),


        # ==========================================
        # SEARCH AND FILTER VALUES
        # ==========================================

        'search_query': search_query,

        'selected_status': selected_status,

        'selected_job_type': selected_job_type,


        # ==========================================
        # DROPDOWN CHOICES
        # ==========================================

        'status_choices': Job.STATUS_CHOICES,

        'job_type_choices': Job.JOB_TYPE_CHOICES,


        # ==========================================
        # PAGINATION
        # ==========================================

        'query_string': query_string,


        # ==========================================
        # CHART ANALYTICS
        # ==========================================

        'status_labels': status_labels,

        'status_values': status_values,

        'job_type_labels': job_type_labels,

        'job_type_values': job_type_values,

        'monthly_labels': monthly_labels,

        'monthly_values': monthly_values,

    }

    return render(
        request,
        'jobs/dashboard.html',
        context
    )


# ==========================================
# ADD JOB VIEW
# ==========================================

@login_required
def add_job(request):

    if request.method == 'POST':

        form = JobForm(request.POST)

        if form.is_valid():

            job = form.save(commit=False)
            job.user = request.user
            job.save()

            messages.success(
                request,
                'Job application added successfully!'
            )

            return redirect('dashboard')

    else:
        form = JobForm()

    return render(
        request,
        'jobs/add_job.html',
        {'form': form}
    )


# ==========================================
# JOB DETAILS VIEW
# ==========================================

@login_required
def job_detail(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        user=request.user
    )

    return render(
        request,
        'jobs/job_detail.html',
        {'job': job}
    )


# ==========================================
# EDIT JOB VIEW
# ==========================================

@login_required
def edit_job(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        user=request.user
    )

    if request.method == 'POST':

        form = JobForm(
            request.POST,
            instance=job
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Job application updated successfully!'
            )

            return redirect('dashboard')

    else:
        form = JobForm(instance=job)

    context = {
        'form': form,
        'job': job,
    }

    return render(
        request,
        'jobs/edit_job.html',
        context
    )


# ==========================================
# DELETE JOB VIEW
# ==========================================

@login_required
def delete_job(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        user=request.user
    )

    if request.method == 'POST':

        job.delete()

        messages.success(
            request,
            'Job application deleted successfully!'
        )

        return redirect('dashboard')

    return render(
        request,
        'jobs/delete_job.html',
        {'job': job}
    )


# ==========================================
# HOME VIEW
# ==========================================

def home(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    return redirect('login')