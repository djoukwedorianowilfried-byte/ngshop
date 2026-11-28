from django.core.management.base import BaseCommand
from django.utils.text import slugify
from shop.models import Category,Product
class Command(BaseCommand):
    help='Ajoute des catégories et produits de démonstration (sans écraser les données existantes).'
    def handle(self,*args,**kwargs):
        samples={
          'Électronique':[('Écouteurs Bluetooth','Accessoire audio sans fil pour vos déplacements.',12500,20),('Montre connectée','Suivez votre activité et recevez vos notifications.',22000,12),('Enceinte portable','Un son clair dans un format compact.',18000,15)],
          'Mode':[('Sac urbain','Sac pratique pour les cours et les sorties.',15000,10),('T-shirt essentiel','T-shirt confortable pour tous les jours.',7500,30)],
          'Maison':[('Lampe décorative','Une touche chaleureuse pour votre intérieur.',9500,8),('Gourde isotherme','Conservez vos boissons à bonne température.',6500,25)],
        }
        for cat_name,products in samples.items():
            cat,_=Category.objects.get_or_create(slug=slugify(cat_name),defaults={'name':cat_name})
            for name,desc,price,stock in products:
                Product.objects.get_or_create(slug=slugify(name),defaults={'category':cat,'name':name,'description':desc,'price':price,'stock':stock,'featured':True})
        self.stdout.write(self.style.SUCCESS('Données de démonstration ajoutées.'))
