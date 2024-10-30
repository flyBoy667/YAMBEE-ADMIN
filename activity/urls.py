from django.urls import path
from activity import views

urlpatterns = [
    path('activity/', views.activity_home, name='activity'),
    path('activity/delete/<str:pk>', views.delete_activity, name='delete-activity'),
    path('activity/employee/', views.employees, name='employee'),
    path('get_employees/', views.get_employees, name='get-employees'),
    path('create_employees/', views.create_employee, name='create-employee'),
]
