from django.shortcuts import render

def show_info(request):
    context = {
        'school':'台北商業大學',
        'subject':'五專資管科',
        'student_id': '11256042',
        'name': '張詠皓'
    }
    return render(request, 'whoami.html', context)
