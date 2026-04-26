from django.urls import path
from .views import secure_payment_login

urlpatterns = [
    path('secure-login/', secure_payment_login, name='secure_login'),
]