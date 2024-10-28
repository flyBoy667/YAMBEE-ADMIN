from django.shortcuts import render

from activity.forms import ActivityForm


# Create your views here.


def activity_home(request):
    form = ActivityForm()
    context = {
        'form': form,
    }
    return render(request, 'activity/home.html', context=context)
