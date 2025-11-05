# /escola_eventos/urls.py
# (Este é o arquivo PRINCIPAL, ao lado do settings.py)

from django.contrib import admin
# A mágica está nesta linha:
from django.urls import path, include  # Garanta que 'include' está aqui
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. URLs de Autenticação
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # 2. A "Ponte" para seu app 'core'
    # Esta linha diz ao Django para carregar o outro arquivo urls.py
    path('', include('core.urls')), 
]