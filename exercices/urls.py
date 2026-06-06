from django.urls import path
from .views import dice_simulation, exceptions_page, poo_page

urlpatterns = [
    path('dice/', dice_simulation, name='dice_simulation'),
    path('exceptions/', exceptions_page, name='exceptions_page'),
    path('poo/', poo_page, name='poo_page'),

]