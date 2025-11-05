from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.db import transaction
from django.contrib import messages
from .models import Evento, Participante, Inscricao
from .forms import EventoForm, ParticipanteForm

# --- 2. Dashboard ---
@login_required
def dashboard(request):
    # O nome do usuário já vem no 'request.user.first_name' ou 'request.user.username'
    return render(request, 'core/dashboard.html')

# --- 3. CRUD Eventos (usando Class-Based Views) ---

class EventoListView(LoginRequiredMixin, ListView):
    model = Evento
    template_name = 'core/evento_list.html'
    context_object_name = 'eventos'

    # Função de Busca
    def get_queryset(self):
        queryset = super().get_queryset()
        busca = self.request.GET.get('busca_titulo')
        if busca:
            queryset = queryset.filter(titulo__icontains=busca) # icontains = case-insensitive
        return queryset

class EventoCreateView(LoginRequiredMixin, CreateView):
    model = Evento
    form_class = EventoForm
    template_name = 'core/evento_form.html'
    success_url = reverse_lazy('evento_list')

class EventoUpdateView(LoginRequiredMixin, UpdateView):
    model = Evento
    form_class = EventoForm
    template_name = 'core/evento_form.html'
    success_url = reverse_lazy('evento_list')

class EventoDeleteView(LoginRequiredMixin, DeleteView):
    model = Evento
    template_name = 'core/evento_confirm_delete.html'
    success_url = reverse_lazy('evento_list')

# --- 4. CRUD Participantes ---

class ParticipanteListView(LoginRequiredMixin, ListView):
    model = Participante
    template_name = 'core/participante_list.html'
    context_object_name = 'participantes'

    # Função de Busca
    def get_queryset(self):
        queryset = super().get_queryset()
        busca = self.request.GET.get('busca')
        if busca:
            # Busca por nome OU e-mail
            queryset = queryset.filter(
                Q(nome__icontains=busca) | Q(email__icontains=busca)
            )
        return queryset

class ParticipanteCreateView(LoginRequiredMixin, CreateView):
    model = Participante
    form_class = ParticipanteForm
    template_name = 'core/participante_form.html'
    success_url = reverse_lazy('participante_list')

class ParticipanteUpdateView(LoginRequiredMixin, UpdateView):
    model = Participante
    form_class = ParticipanteForm
    template_name = 'core/participante_form.html'
    success_url = reverse_lazy('participante_list')

class ParticipanteDeleteView(LoginRequiredMixin, DeleteView):
    model = Participante
    template_name = 'core/participante_confirm_delete.html'
    success_url = reverse_lazy('participante_list')


# --- 5. Gestão de Inscrições (Lógica Complexa) ---

# REQUISITO: Implementar um algoritmo de ordenação (Insertion Sort)
def insertion_sort_eventos(eventos_list):
    # 'eventos_list' é uma lista de objetos Evento. Vamos ordenar pelo 'titulo'.
    for i in range(1, len(eventos_list)):
        chave_obj = eventos_list[i] # O objeto Evento
        titulo_chave = chave_obj.titulo.lower() # Ignora maiúsculas/minúsculas
        j = i - 1
        
        # Move os elementos que são maiores que a chave
        while j >= 0 and eventos_list[j].titulo.lower() > titulo_chave:
            eventos_list[j + 1] = eventos_list[j]
            j -= 1
        eventos_list[j + 1] = chave_obj
    return eventos_list

@login_required
def gestao_inscricoes(request):
    
    if request.method == 'POST':
        id_evento = request.POST.get('id_evento')
        id_participante = request.POST.get('id_participante')

        try:
            # @transaction.atomic garante que o bloco execute como uma transação
            with transaction.atomic():
                # 1. Busca o evento e TRAVA a linha no banco de dados (SELECT ... FOR UPDATE)
                # Isso impede que dois usuários se inscrevam na última vaga ao mesmo tempo
                evento = Evento.objects.select_for_update().get(pk=id_evento)
                participante = Participante.objects.get(pk=id_participante)

                # 2. Conta vagas (lógica movida para o @property do model)
                if evento.esgotado:
                    # 3. REQUISITO: Alerta Claro
                    messages.error(request, 'Vagas Esgotadas!')
                else:
                    # 4. Tenta criar a inscrição
                    Inscricao.objects.create(
                        evento=evento, 
                        participante=participante
                        # data_hora_inscricao é auto_now_add
                    )
                    messages.success(request, f'Inscrição de {participante.nome} em {evento.titulo} realizada!')

        except Exception as e:
            # Verifica se foi um erro de duplicidade (unique_together)
            if 'UNIQUE constraint' in str(e):
                messages.error(request, 'Este participante já está inscrito neste evento.')
            else:
                messages.error(request, f'Ocorreu um erro: {e}')
                
        return redirect('gestao_inscricoes')

    # Se for GET (carregando a página)
    # 1. Busca os dados
    eventos_qs = Evento.objects.all()
    participantes = Participante.objects.order_by('nome')
    
    # 2. REQUISITO: Ordenação Alfabética
    # Convertemos o QuerySet para uma lista para usar o algoritmo
    eventos_ordenados = insertion_sort_eventos(list(eventos_qs))
    
    context = {
        'eventos': eventos_ordenados,
        'participantes': participantes
    }
    return render(request, 'core/gestao_inscricoes.html', context)