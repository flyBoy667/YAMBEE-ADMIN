from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404

from activity.forms import ActivityForm
from activity.models import Activity
from services.users import get_users, Session, create_user


# Create your views here.


def activity_home(request):
    users = get_users()
    form = ActivityForm()
    activities = Activity.objects.all()

    context = {
        'form': form,
        'activities': activities,
        'users': users
    }

    if request.method == 'POST':
        form = ActivityForm(request.POST)
        if form.is_valid():
            print('yes')
            form.save()
            return redirect('activity')

    return render(request, 'activity/home.html', context=context)


def delete_activity(request, pk):
    activity = get_object_or_404(Activity, id=pk)

    if request.method == 'POST':
        activity.delete()
        return redirect('activity')


def employees(request):
    users = get_users()

    context = {
        'users': users
    }

    return render(request, 'activity/employee.html', context=context)


def get_employees(request):
    users = get_users()
    if users:
        # Convertir chaque instance de `User` en un dictionnaire
        users_data = [
            {
                "id": user.id,
                "name": user.name,
                "pc_address_mac": user.pc_address_mac,
                "phone_address_mac": user.phone_address_mac,
                "phone_number": user.phone_number,
                "activity": user.activity,
                "pointed": user.pointed,
            }
            for user in users
        ]
    else:
        users_data = []

    return JsonResponse({"result": users_data})


def create_employee(request):
    if request.method == "POST":
        data = request.POST
        with Session() as session:
            create_user(session, data)

    return render(request, "activity/employee.html")
