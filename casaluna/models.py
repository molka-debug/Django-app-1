from django.db import models
class Proprietaire(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20)
    date_inscription = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Maison(models.Model):
    TYPE_CHOICES = [
        ('villa', 'Villa'),
        ('appartement', 'Appartement'),
        ('studio', 'Studio'),
        ('maison', 'Maison'),
        ('chalet', 'Chalet'),
    ]
    proprietaire = models.ForeignKey(
        Proprietaire,
        on_delete=models.CASCADE,
        related_name='maisons'
    )
    titre = models.CharField(max_length=200)
    type_logement = models.CharField(max_length=20,
        choices=TYPE_CHOICES, default='maison')
    ville = models.CharField(max_length=100)
    adresse = models.CharField(max_length=255)
    description = models.TextField()
    prix_nuit = models.DecimalField(max_digits=8, decimal_places=2)
    nb_chambres = models.PositiveIntegerField(default=1)
    capacite = models.PositiveIntegerField(default=2)
    image = models.ImageField(upload_to='maisons/',
        blank=True, null=True)
    disponible = models.BooleanField(default=True)
    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titre} – {self.ville}"

    class Meta:
        ordering = ['-date_ajout']

