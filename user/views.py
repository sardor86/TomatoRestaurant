from django.shortcuts import render
from django.core.handlers.wsgi import WSGIRequest
from django.contrib.auth import authenticate, login, get_user_model
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .forms import UserRegisterForm, UserLoginForm

User = get_user_model()


def user_account(request: WSGIRequest):
    contex: dict = {
        'title': 'account'
    }

    if request.user.is_authenticated:
        return render(request,
                      'user/templates/shop_account.html',
                      contex)
    return render(request,
                  'user/templates/login_register.html',
                  contex)


@require_POST
def user_register(request: WSGIRequest):
    contex: dict = {}

    if request.user.is_anonymous and request.method == "POST":
        form = UserRegisterForm(request.POST)

        if form.is_valid():
            user_data = form.cleaned_data
            email = user_data['email']
            username = user_data['username']
            if User.objects.filter(username=username).exists():
                contex['register_error'] = 'username is already registered'
            elif User.objects.filter(email__iexact=email).exists():
                contex['register_error'] = 'email is already registered'
            else:
                user = form.save(commit=False)
                user.username = username
                user.email = email
                user.is_active = True
                user.save()
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
                return render(request, 'user/templates/success.html')
        else:
            if User.objects.filter(username=request.POST.get('username', '')).exists():
                contex['register_error'] = 'username is already registered'
            elif User.objects.filter(email__iexact=request.POST.get('email', '')).exists():
                contex['register_error'] = 'email is already registered'
            else:
                contex['register_error'] = 'form is invalid'

        return render(request, 'user/templates/login_register.html', contex, status=400)
    return render(request, 'user/templates/login_register.html', contex, status=405)


@require_POST
def user_login(request: WSGIRequest):
    contex: dict = {}

    if request.user.is_anonymous and request.method == "POST":
        form = UserLoginForm(request.POST)

        if form.is_valid():
            user_data = form.cleaned_data

            username = user_data['username']
            password = user_data['password']

            auth_user = authenticate(request, username=username, password=password)
            if auth_user:
                login(request, auth_user)
                return render(request, 'user/templates/success.html', contex)
            else:
                contex['login_error'] = 'username or password is incorrect'
        else:
            contex['login_error'] = 'form is invalid'

        return render(request,
                      'user/templates/login_register.html',
                      contex,
                      status=400)
    return render(request, 'user/templates/login_register.html', contex, status=405)

