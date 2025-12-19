import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mythsite.settings')
django.setup()

from research.models import Culture, Region, Source, Deity, Myth

c, _ = Culture.objects.get_or_create(name='Greek')
r, _ = Region.objects.get_or_create(name='Mediterranean')
s, _ = Source.objects.get_or_create(title='Homer, The Iliad', author='Homer', year=-800)
d, _ = Deity.objects.get_or_create(name='Zeus', culture=c, domains='sky, thunder')

m, created = Myth.objects.get_or_create(
    title='Héraclès et les douze travaux',
    defaults={
        'summary': 'Héraclès accompli les douze travaux',
        'text': '=Texte complet du mythe ici',
        'culture': c,
        'region': r,
    }
)
if created:
    m.sources.add(s)
    m.deities.add(d)
    m.tags.add('war', 'honor')

print('Myth id:', m.id)
