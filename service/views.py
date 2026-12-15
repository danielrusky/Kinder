from django.shortcuts import render, redirect, get_object_or_404


def contactr(request):
    context = {
        'title': 'Контакты'
    }
    return render(request, 'service/contactr.html', context)


def trevor(request):
    return render(request, 'service/trevor.html')


def trevor_two(request):
    return render(request, 'service/trevor_two.html')


def html_academy(request):
    return render(request, 'service/html_academy.html')


def base(request):
    return render(request, 'service/base.html')


def artur(request):
    return render(request, 'service/artur.html')


def artur_two(request):
    return render(request, 'catalog/newtab/artur_two.html')


def checkout(request):
    return render(request, 'catalog/checkout.html')


def crontab(request):
    return render(request, 'catalog/newtab/crontab.html')


def building(request):
    return render(request, 'catalog/newtab/building.html')


def buildoff(request):
    return render(request, 'catalog/newtab/buildoff.html')

