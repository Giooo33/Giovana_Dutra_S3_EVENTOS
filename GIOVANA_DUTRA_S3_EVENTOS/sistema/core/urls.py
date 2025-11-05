# Crie este arquivo
from django.urls import path, include
from . import views
from django.contrib import admin
from django.contrib.auth import views as auth_views


urlpatterns = [
    # 2. Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # 3. CRUD Eventos
    path('eventos/', views.EventoListView.as_view(), name='evento_list'),
    path('eventos/novo/', views.EventoCreateView.as_view(), name='evento_create'),
    path('eventos/editar/<int:pk>/', views.EventoUpdateView.as_view(), name='evento_update'),
    path('eventos/excluir/<int:pk>/', views.EventoDeleteView.as_view(), name='evento_delete'),
    
    # 4. CRUD Participantes
    path('participantes/', views.ParticipanteListView.as_view(), name='participante_list'),
    path('participantes/novo/', views.ParticipanteCreateView.as_view(), name='participante_create'),
    path('participantes/editar/<int:pk>/', views.ParticipanteUpdateView.as_view(), name='participante_update'),
    path('participantes/excluir/<int:pk>/', views.ParticipanteDeleteView.as_view(), name='participante_delete'),
    
    # 5. Gestão de Inscrições
    path('inscricoes/', views.gestao_inscricoes, name='gestao_inscricoes'),
]