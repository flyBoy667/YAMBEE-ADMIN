from django.urls import path
from activity import views

urlpatterns = [
    path('activity/', views.activity_home, name='activity'),
    path('activity/delete/<str:pk>', views.delete_activity, name='delete-activity')
]
