from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.core.handlers.wsgi import WSGIRequest

from base.models import MenuModel, MenuGroupModel, TeamsModel, GalleryModel

from base.forms import MessageForm, ReservationForm


def main_page(request: WSGIRequest):
    contex: dict = {
        'menu': MenuModel.objects.all(),
        'groups': MenuGroupModel.objects.all()
    }

    return render(
        request,
        'base/templates/index.html',
        contex
    )


def menu_page(request: WSGIRequest):
    contex: dict = {
        'title': 'menu',
        'menu': MenuModel.objects.all(),
        'groups': MenuGroupModel.objects.all()
    }

    return render(
        request,
        'base/templates/menu.html',
        contex
    )


def reservation_page(request: WSGIRequest):
    form = ReservationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return render(request, 'user/templates/success.html')
    return render(
        request,
        'base/templates/reservation.html',
        context={'title': 'reservation', 'form': form},
        status=400 if request.method == 'POST' else 200,
    )


def about_page(request: WSGIRequest):
    contex: dict = {
        'title': 'about',
        'group': TeamsModel.objects.all()
    }

    return render(
        request,
        'base/templates/about.html',
        contex
    )


def gallery_page(request: WSGIRequest):
    contex: dict = {
        'title': 'gallery',
        'gallery': GalleryModel.objects.all()
    }
    return render(
        request,
        'base/templates/gallery.html',
        contex
    )


def contact_page(request: WSGIRequest):
    contex: dict = {
        'title': 'contact'
    }

    return render(
        request,
        'base/templates/contact.html',
        contex
    )


@require_http_methods(['GET', 'POST'])
def message(request: WSGIRequest):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            return render(request, 'user/templates/success.html')
        return render(request, 'base/templates/contact.html', {'title': 'contact', 'form': form}, status=400)
    return contact_page(request)
