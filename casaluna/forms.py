from django import forms
from .models import Proprietaire, Maison

class ProprietaireForm(forms.ModelForm):
    class Meta:
        model = Proprietaire
        fields = ['nom', 'prenom', 'email', 'telephone']
        widgets = {
            'nom': forms.TextInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Nom'}),
            'prenom': forms.TextInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Prénom'}),
            'email': forms.EmailInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Email'}),
            'telephone': forms.TextInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Téléphone'}),
        }

class MaisonForm(forms.ModelForm):
    class Meta:
        model = Maison
        fields = ['proprietaire', 'titre', 'type_logement',
                  'ville', 'adresse', 'description',
                  'prix_nuit', 'nb_chambres', 'capacite',
                  'image', 'disponible']
        widgets = {
            'proprietaire': forms.Select(
                attrs={'class': 'form-select'}),
            'titre': forms.TextInput(
                attrs={'class': 'form-control'}),
            'type_logement': forms.Select(
                attrs={'class': 'form-select'}),
            'ville': forms.TextInput(
                attrs={'class': 'form-control'}),
            'adresse': forms.TextInput(
                attrs={'class': 'form-control'}),
            'description': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 4}),
            'prix_nuit': forms.NumberInput(
                attrs={'class': 'form-control'}),
            'nb_chambres': forms.NumberInput(
                attrs={'class': 'form-control'}),
            'capacite': forms.NumberInput(
                attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(
                attrs={'class': 'form-control'}),
            'disponible': forms.CheckboxInput(
                attrs={'class': 'form-check-input'}),
        }