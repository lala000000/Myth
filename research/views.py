from django.db.models import Q
from django.views.generic import ListView, DetailView
from .models import Myth


class MythListView(ListView):
	model = Myth
	paginate_by = 10
	template_name = 'research/myth_list.html'

	def get_queryset(self):
		qs = super().get_queryset()
		q = self.request.GET.get('q', '').strip()
		if q:
			qs = qs.filter(
				Q(title__icontains=q)
				| Q(summary__icontains=q)
				| Q(text__icontains=q)
				| Q(deities__name__icontains=q)
				| Q(culture__name__icontains=q)
			).distinct()
		return qs

	def get_context_data(self, **kwargs):
		ctx = super().get_context_data(**kwargs)
		#kwargs = 
		from .models import Creature, Deity

		q = self.request.GET.get('q', '').strip()

		creatures_qs = Creature.objects.all()
		deities_qs = Deity.objects.all()
		if q:
			creatures_qs = creatures_qs.filter(
				Q(name__icontains=q) | Q(origin__icontains=q) | Q(description__icontains=q)
			).distinct()
			deities_qs = deities_qs.filter(
				Q(name__icontains=q) | Q(origin__icontains=q) | Q(description__icontains=q)
			).distinct()

		ctx['creatures'] = creatures_qs[:8]
		ctx['deities'] = deities_qs[:8]
		ctx['q'] = q
		return ctx


class MythDetailView(DetailView):
	model = Myth
	template_name = 'research/myth_detail.html'
