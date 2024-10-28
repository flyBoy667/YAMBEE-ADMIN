from django.shortcuts import render, redirect

from activity.forms import ActivityForm
from activity.models import Activity


# Create your views here.


def activity_home(request):
    form = ActivityForm()
    activities = Activity.objects.all()

    context = {
        'form': form,
        'activities': activities
    }

    if request.method == 'POST':
        form = ActivityForm(request.POST)
        print('ok')
        if form.is_valid():
            print('yes')
            form.save()
            return redirect('activity')

    return render(request, 'activity/home.html', context=context)
