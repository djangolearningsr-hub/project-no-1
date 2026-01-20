from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # 👤 EMPLOYEE
    path('dashboard/employee/', views.employee_dashboard, name='employee_dashboard'),
    path('employee/profile/', views.employee_profile, name='employee_profile'),
    path('employee/documents/', views.employee_documents, name='employee_documents'),
    path('employee/id-card/request/', views.id_card_request, name='id_card_request'),
    path('employee/id-card/tracking/', views.id_card_tracking, name='id_card_tracking'),

    # 🧑‍💼 HR
    path('dashboard/hr/', views.hr_dashboard, name='hr_dashboard'),
    path('hr/review/<int:pk>/', views.hr_review_request, name='hr_review'),
]
