from django.contrib import admin
from .models import Culture, Region, Source, Deity, Myth


@admin.register(Culture)
class CultureAdmin(admin.ModelAdmin):
	search_fields = ('name',)


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
	search_fields = ('name',)


@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
	list_display = ('title', 'author', 'year')
	search_fields = ('title', 'author')


@admin.register(Deity)
class DeityAdmin(admin.ModelAdmin):
	list_display = ('name', 'origin', 'created')
	search_fields = ('name', 'origin')
	readonly_fields = ('created',)

@admin.register(Myth)
class MythAdmin(admin.ModelAdmin):
	list_display = ('title', 'culture', 'region', 'created')
	search_fields = ('title', 'summary', 'text')
	list_filter = ('culture', 'region')


from .models import Creature


@admin.register(Creature)
class CreatureAdmin(admin.ModelAdmin):
	list_display = ('name', 'origin', 'created')
	search_fields = ('name', 'origin')
	readonly_fields = ('created',)
