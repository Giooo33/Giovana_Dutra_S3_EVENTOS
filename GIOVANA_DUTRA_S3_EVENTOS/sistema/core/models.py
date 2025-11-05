from django.db import models
from django.core.validators import MinValueValidator, EmailValidator

# 3. Modelo de Evento
class Evento(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField(blank=True, null=True)
    data_hora = models.DateTimeField()
    local = models.CharField(max_length=200, blank=True)
    
    # Validação (>= 0) direto no modelo
    vagas_totais = models.IntegerField(
        validators=[MinValueValidator(0)]
    )

    def __str__(self):
        return self.titulo
    
    # Função para calcular vagas restantes (útil no template)
    @property
    def vagas_restantes(self):
        ocupadas = self.inscricoes.count()
        return self.vagas_totais - ocupadas
    
    @property
    def esgotado(self):
        return self.vagas_restantes <= 0

# 4. Modelo de Participante
class Participante(models.Model):
    nome = models.CharField(max_length=100)
    # Validação de e-mail (formato e unicidade)
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    telefone = models.CharField(max_length=20, blank=True, null=True)
    
    def __str__(self):
        return f"{self.nome} ({self.email})"

# 5. Modelo de Inscrição
class Inscricao(models.Model):
    # 'related_name' permite fazer evento.inscricoes.all()
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='inscricoes')
    participante = models.ForeignKey(Participante, on_delete=models.CASCADE, related_name='inscricoes')
    # Salva a data e hora exatas da criação
    data_hora_inscricao = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Garante que um participante não se inscreva duas vezes no mesmo evento
        unique_together = ('evento', 'participante')

    def __str__(self):
        return f"{self.participante.nome} em {self.evento.titulo}"
    
class Meta:
        # Garante que um participante não se inscreva duas vezes no mesmo evento
        unique_together = ('evento', 'participante')