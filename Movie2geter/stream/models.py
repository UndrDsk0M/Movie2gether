from django.db import models
from django.utils.translation import gettext_lazy as _
import uuid

class Room(models.Model):
    code = models.SlugField(_("code"), default=uuid.uuid4, unique=True, editable=False)
    maximum = models.IntegerField(_("maximum"), default=2)
    started_at = models.DateTimeField(_("started time"), auto_now=False, auto_now_add=True)
    video = models.FileField(_("film"), upload_to='media/video', blank=True)

    def __str__(self):
        return self.code

    def get_absolute_url(self):
        return reverse("Room_detail", kwargs={"pk": self.pk})

