from django.urls import path
from .views import dice_simulation

urlpatterns = [
    path('dice/', dice_simulation, name='dice_simulation'),
]