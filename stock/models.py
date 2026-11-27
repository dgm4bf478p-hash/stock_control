from django.db import models


class Product(models.Model):
    name = models.CharField("Тауар атауы", max_length=200)
    quantity = models.PositiveIntegerField("Ағымдағы саны", default=0)
    min_quantity = models.PositiveIntegerField("Ең аз қор мөлшері", default=0)

    class Meta:
        ordering = ["name"]

    @property
    def is_low(self):
        return self.quantity <= self.min_quantity

    def __str__(self):
        return self.name
