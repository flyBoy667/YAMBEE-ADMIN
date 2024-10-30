from django.shortcuts import render, redirect, get_object_or_404

from activity.forms import ActivityForm
from activity.models import Activity
from services.users import get_users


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
