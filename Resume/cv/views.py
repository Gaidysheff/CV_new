from django.shortcuts import render
from django.utils.translation import gettext as _


def home(request):
    context = {
        'title': _('Main Page')
    }
    return render(request, 'cv/index.html', context)


def educationOne(request):
    context = {
        'title': _('University')
    }
    return render(request, 'cv/education-1.html', context)


def educationTwo(request):
    context = {
        'title': 'MBA'
    }
    return render(request, 'cv/education-2.html', context)


def educationThree(request):
    context = {
        'title': _('Training Courses')
    }
    return render(request, 'cv/education-3.html', context)


def educationFour(request):
    context = {
        'title': _('IT Skills')
    }
    return render(request, 'cv/education-4.html', context)


def assignmentsLT(request):
    context = {
        'title': _('Long-Term Assignment')
    }
    return render(request, 'cv/assignments.html', context)


def assignmentsST(request):
    context = {
        'title': _('Short-Term Assignment')
    }
    return render(request, 'cv/assignments_st.html', context)


def portfolio(request):
    context = {
        'title': _('Portfolio')
    }
    return render(request, 'cv/portfolio.html', context)


def portfolio_createx(request):
    context = {
        'title': _('Createx Sample')
    }
    return render(request, 'cv/portfolio_createx.html', context)


def portfolio_finsweet(request):
    context = {
        'title': _('Finsweet Sample')
    }
    return render(request, 'cv/portfolio_finsweet.html', context)

def portfolio_diploma(request):
    context = {
        'title': _('My Diploma project')
    }
    return render(request, 'cv/portfolio_diploma.html', context)