from django import forms
from .models import Evento, Participante

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['titulo', 'descricao', 'data_hora', 'local', 'vagas_totais']
        
        # Define os widgets (campos HTML)
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'data_hora': forms.DateTimeInput(
                attrs={'type': 'datetime-local', 'class': 'form-control'},
                format='%Y-m-%dT%H:%M'
            ),
            'local': forms.TextInput(attrs={'class': 'form-control'}),
            'vagas_totais': forms.NumberInput(attrs={'class': 'form-control'}),
        }
        # Define os rótulos (labels)
        labels = {
            'data_hora': 'Data e Hora',
            'vagas_totais': 'Vagas Totais',
        }

class ParticipanteForm(forms.ModelForm):
    class Meta:
        model = Participante
        fields = ['nome', 'email', 'telefone']
        
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'nome': 'Nome Completo',
        }