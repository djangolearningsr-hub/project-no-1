# from django.shortcuts import render

# # Create your views here.
# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.decorators import login_required, user_passes_test
# from .forms import RegisterForm

# # ---------- REGISTER ----------
# def register(request):
#     form = RegisterForm(request.POST or None)
#     if form.is_valid():
#         user = form.save(commit=False)
#         user.set_password(form.cleaned_data['password'])
#         user.role = 'EMPLOYEE'  
#         user.save()
#         return redirect('login')
#     return render(request, 'accounts/register.html', {'form': form})


# # ---------- LOGIN ----------
# def user_login(request):
#     if request.method == "POST":
#         user = authenticate(
#             request,
#             username=request.POST['username'],
#             password=request.POST['password']
#         )
#         if user:
#             login(request, user)
#             if user.role == 'EMPLOYEE':
#                 return redirect('employee_dashboard')
#             else:
#                 return redirect('hr_dashboard')
#     return render(request, 'accounts/login.html')

# # ---------- DASHBOARDS ----------
# @login_required
# def employee_dashboard(request):
#     return render(request, 'accounts/employee_dashboard.html')

# @login_required
# def hr_dashboard(request):
#     return render(request, 'accounts/hr_dashboard.html')
# def user_logout(request):
#     logout(request)
#     return redirect('login')


# from django.contrib.auth.decorators import login_required
# from .models import EmployeeProfile, EmployeeDocument
# from .forms import EmployeeProfileForm, EmployeeDocumentForm

# @login_required
# def employee_profile(request):
#     profile, created = EmployeeProfile.objects.get_or_create(user=request.user)
#     form = EmployeeProfileForm(request.POST or None, instance=profile)

#     if form.is_valid():
#         form.save()

#     return render(request, 'accounts/employee_profile.html', {'form': form})


# @login_required
# def employee_documents(request):
#     form = EmployeeDocumentForm(request.POST or None, request.FILES or None)

#     if form.is_valid():
#         doc = form.save(commit=False)
#         doc.employee = request.user
#         doc.save()

#     documents = EmployeeDocument.objects.filter(employee=request.user)

#     return render(request, 'accounts/employee_documents.html', {
#         'form': form,
#         'documents': documents
#     })


# from .models import IDCardRequest
# from .forms import IDCardRequestForm
# from django.contrib.auth.decorators import login_required

# @login_required
# def id_card_request(request):
#     form = IDCardRequestForm(request.POST or None)
#     if form.is_valid():
#         obj = form.save(commit=False)
#         obj.employee = request.user
#         obj.save()
#     return render(request, 'accounts/id_card_request.html', {'form': form})


# @login_required
# def id_card_tracking(request):
#     requests = IDCardRequest.objects.filter(employee=request.user)
#     return render(request, 'accounts/id_card_tracking.html', {'requests': requests})

# from django.contrib.auth.decorators import user_passes_test
# from .models import IDCardRequest, IDCardReview
# from django.shortcuts import get_object_or_404, redirect

 
# @user_passes_test(is_hr)
# def hr_dashboard(request):
#     requests = IDCardRequest.objects.all()
#     return render(request, 'accounts/hr_dashboard.html', {'requests': requests})




# def hr_review_request(request, pk):
#     req = get_object_or_404(IDCardRequest, id=pk)

#     if request.method == "POST":
#         comment = request.POST.get('comment')
#         status = request.POST.get('status')

#         req.status = status
#         req.save()

#         IDCardReview.objects.create(
#             request=req,
#             hr=request.user,
#             comment=comment
#         )
#         return redirect('hr_dashboard')

#     return render(request, 'accounts/hr_review.html', {'req': req})

# def is_hr(user):
#     return user.role == 'HR'







from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test

from .forms import (
    RegisterForm,
    EmployeeProfileForm,
    EmployeeDocumentForm,
    IDCardRequestForm
)

from .models import (
    EmployeeProfile,
    EmployeeDocument,
    IDCardRequest,
    IDCardReview
)

# =======================
# PERMISSIONS
# =======================

def is_hr(user):
    return user.is_authenticated and user.role == 'HR'


# =======================
# AUTH
# =======================

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.role = 'EMPLOYEE'
        user.save()
        return redirect('login')
    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            if user.role == 'EMPLOYEE':
                return redirect('employee_dashboard')
            return redirect('hr_dashboard')
    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


# =======================
# EMPLOYEE VIEWS
# =======================

@login_required
def employee_dashboard(request):
    return render(request, 'accounts/employee_dashboard.html')


@login_required
def employee_profile(request):
    profile, _ = EmployeeProfile.objects.get_or_create(user=request.user)
    form = EmployeeProfileForm(request.POST or None, instance=profile)

    if form.is_valid():
        form.save()

    return render(request, 'accounts/employee_profile.html', {'form': form})


@login_required
def employee_documents(request):
    form = EmployeeDocumentForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        doc = form.save(commit=False)
        doc.employee = request.user
        doc.save()

    documents = EmployeeDocument.objects.filter(employee=request.user)
    return render(request, 'accounts/employee_documents.html', {
        'form': form,
        'documents': documents
    })


@login_required
def id_card_request(request):
    form = IDCardRequestForm(request.POST or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.employee = request.user
        obj.save()
    return render(request, 'accounts/id_card_request.html', {'form': form})


@login_required
def id_card_tracking(request):
    requests = IDCardRequest.objects.filter(employee=request.user)
    return render(request, 'accounts/id_card_tracking.html', {'requests': requests})


# =======================
# HR VIEWS
# =======================

@user_passes_test(is_hr)
def hr_dashboard(request):
    requests = IDCardRequest.objects.all()
    return render(request, 'accounts/hr_dashboard.html', {'requests': requests})


@user_passes_test(is_hr)
def hr_review_request(request, pk):
    req = get_object_or_404(IDCardRequest, id=pk)

    if request.method == "POST":
        comment = request.POST.get('comment')
        status = request.POST.get('status')

        req.status = status
        req.save()

        IDCardReview.objects.create(
            request=req,
            hr=request.user,
            comment=comment
        )
        return redirect('hr_dashboard')

    return render(request, 'accounts/hr_review.html', {'req': req})
