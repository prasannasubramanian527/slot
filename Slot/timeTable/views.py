from django.shortcuts import render

# Create your views here.
def time_table(request):
    return render(request, 'timeTable/slot.html')