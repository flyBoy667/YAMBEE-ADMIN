from django.urls import path
from activity import views

urlpatterns = [
    path('activity/', views.activity_home, name='activity')
]
