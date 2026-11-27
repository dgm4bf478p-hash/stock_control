from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=200, verbose_name="Тауар атауы")),
                ("quantity", models.PositiveIntegerField(default=0, verbose_name="Ағымдағы саны")),
                ("min_quantity", models.PositiveIntegerField(default=0, verbose_name="Ең аз қор мөлшері")),
            ],
            options={
                "ordering": ["name"],
            },
        ),
    ]
