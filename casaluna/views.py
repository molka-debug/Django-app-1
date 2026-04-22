from django.shortcuts import (
     render, redirect, get_object_or_404)
from .models import Proprietaire, Maison
from .forms import ProprietaireForm, MaisonForm

# ── Accueil ─────────────────────────────────────
def accueil(request):
    total = Maison.objects.filter(disponible=True).count()
    maisons = Maison.objects.filter(disponible=True)[:6]
    return render(request, 'casaluna/accueil.html',
        {'total': total, 'maisons': maisons})

# ── Maisons CRUD ─────────────────────────────────
def liste_maisons(request):
    maisons = Maison.objects.select_related(
        'proprietaire').all()
    return render(request,
        'casaluna/liste_maisons.html',
        {'maisons': maisons})

def ajouter_maison(request):
    if request.method == 'POST':
        form = MaisonForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_maisons')
    else:
        form = MaisonForm()
    return render(request,
        'casaluna/form_maison.html',
        {'form': form, 'action': 'Ajouter'})

def modifier_maison(request, pk):
    maison = get_object_or_404(Maison, pk=pk)
    if request.method == 'POST':
        form = MaisonForm(request.POST,
            request.FILES, instance=maison)
        if form.is_valid():
            form.save()
            return redirect('liste_maisons')
    else:
        form = MaisonForm(instance=maison)
    return render(request,
        'casaluna/form_maison.html',
        {'form': form, 'action': 'Modifier',
         'maison': maison})

def supprimer_maison(request, pk):
    maison = get_object_or_404(Maison, pk=pk)
    if request.method == 'POST':
        maison.delete()
        return redirect('liste_maisons')
    return render(request,
        'casaluna/confirmer_suppression.html',
        {'objet': maison, 'type': 'la maison'})

def detail_maison(request, pk):
    maison = get_object_or_404(Maison, pk=pk)
    return render(request,
        'casaluna/detail_maison.html',
        {'maison': maison})

# ── Propriétaires CRUD ───────────────────────────
def liste_proprietaires(request):
    props = Proprietaire.objects.prefetch_related(
        'maisons').all()
    return render(request,
        'casaluna/liste_proprietaires.html',
        {'proprietaires': props})
def detail_proprietaire(request, pk):
    proprietaire = get_object_or_404(Proprietaire, pk=pk)
    return render(request, 'casaluna/detail_proprietaire.html', {
        'proprietaire': proprietaire
    })
def ajouter_proprietaire(request):
    if request.method == 'POST':
        form = ProprietaireForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_proprietaires')
    else:
        form = ProprietaireForm()
    return render(request,
        'casaluna/form_proprietaire.html',
        {'form': form, 'action': 'Ajouter'})

def modifier_proprietaire(request, pk):
    p = get_object_or_404(Proprietaire, pk=pk)
    if request.method == 'POST':
        form = ProprietaireForm(request.POST,
            instance=p)
        if form.is_valid():
            form.save()
            return redirect('liste_proprietaires')
    else:
        form = ProprietaireForm(instance=p)
    return render(request,
        'casaluna/form_proprietaire.html',
        {'form': form, 'action': 'Modifier'})

def supprimer_proprietaire(request, pk):
    p = get_object_or_404(Proprietaire, pk=pk)
    if request.method == 'POST':
        p.delete()
        return redirect('liste_proprietaires')
    return render(request,
        'casaluna/confirmer_suppression.html',
        {'objet': p, 'type': 'le propriétaire'} 
)