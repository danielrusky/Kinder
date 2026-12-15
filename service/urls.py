from django.urls import path

from service.apps import ServiceConfig
from service.views import trevor, base, artur, artur_two, crontab, contactr, building, \
    buildoff, trevor_two, html_academy

app_name = ServiceConfig.name

urlpatterns = [
    path('crontab/', crontab, name='crontab'),
    # path('contact/', contact, name='contact'),
    # path('contactr/', contactr, name='contactr'),
    path('trevor/', trevor, name='trevor'),
    path('trevor_two/', trevor_two, name='trevor_two'),
    path('html_academy/', html_academy, name='html_academy'),
    path('base/', base, name='base'),
    path('artur/', artur, name='artur'),
    path('artur_two/', artur_two, name='artur_two'),
    path('building/', building, name='building'),
    path('buildoff/', buildoff, name='buildoff'),
]