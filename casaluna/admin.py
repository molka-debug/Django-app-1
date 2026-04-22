from django.contrib import admin

from .models import Proprietaire, Maison

@admin.register(Proprietaire)
class ProprietaireAdmin(admin.ModelAdmin):
    list_display = [
        'nom','prenom','email','telephone']
    search_fields = ['nom','email']

@admin.register(Maison)
class MaisonAdmin(admin.ModelAdmin):
    list_display = [
        'titre','ville','proprietaire',
        'prix_nuit','disponible']
    list_filter = ['type_logement','disponible']
    search_fields = ['titre','ville']
