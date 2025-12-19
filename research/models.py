from django.db import models



class Culture(models.Model):
	name = models.CharField(max_length=100, unique=True)

	def __str__(self) -> str:
		return self.name


class Region(models.Model):
	name = models.CharField(max_length=100)

	def __str__(self) -> str:
		return self.name


class Source(models.Model):
	title = models.CharField(max_length=300)
	author = models.CharField(max_length=200, blank=True)
	year = models.PositiveIntegerField(null=True, blank=True)

	def __str__(self) -> str:
		return self.title


class Deity(models.Model):
	name = models.CharField(max_length=200)
	origin = models.CharField(max_length=200, blank=True, help_text="Optional origin/culture name")
	image_url = models.URLField(blank=True, help_text="Optional image URL for the deity")
	description = models.TextField(blank=True)
	domains = models.TextField(blank=True)
	created = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created"]

	def __str__(self) -> str:
		return self.name
	


class Myth(models.Model):
	title = models.CharField(max_length=300)
	summary = models.TextField(blank=True)
	text = models.TextField(blank=True)
	culture = models.ForeignKey(Culture, on_delete=models.SET_NULL, null=True, blank=True)
	region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True, blank=True)
	sources = models.ManyToManyField(Source, blank=True)
	deities = models.ManyToManyField(Deity, blank=True)
	created = models.DateTimeField(auto_now_add=True)

	def __str__(self) -> str:
		return self.title


class Creature(models.Model):
	name = models.CharField(max_length=200)
	origin = models.CharField(max_length=200, blank=True, help_text="Culture ou origine")
	image_url = models.URLField(blank=True, help_text="URL de l'image")
	description = models.TextField(blank=True)
	created = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created"]

	def __str__(self) -> str:
		return self.name
	
