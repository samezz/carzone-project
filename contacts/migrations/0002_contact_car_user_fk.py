import datetime

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


def copy_legacy_ids(apps, schema_editor):
    Contact = apps.get_model('contacts', 'Contact')
    Car = apps.get_model('cars', 'Car')
    User = apps.get_model(*settings.AUTH_USER_MODEL.split('.'))

    for contact in Contact.objects.all():
        legacy_car = contact.legacy_car_pk
        if legacy_car and Car.objects.filter(pk=legacy_car).exists():
            contact.car_id = legacy_car

        legacy_user = contact.legacy_user_pk
        if legacy_user and User.objects.filter(pk=legacy_user).exists():
            contact.user_id = legacy_user
        else:
            contact.user_id = None

        contact.save(update_fields=['car', 'user'])


class Migration(migrations.Migration):

    dependencies = [
        ('cars', '0007_alter_car_doors'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('contacts', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='contact',
            old_name='car_id',
            new_name='legacy_car_pk',
        ),
        migrations.RenameField(
            model_name='contact',
            old_name='user_id',
            new_name='legacy_user_pk',
        ),
        migrations.AddField(
            model_name='contact',
            name='car',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                to='cars.car',
            ),
        ),
        migrations.AddField(
            model_name='contact',
            name='user',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        migrations.RunPython(copy_legacy_ids, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name='contact',
            name='legacy_car_pk',
        ),
        migrations.RemoveField(
            model_name='contact',
            name='legacy_user_pk',
        ),
        migrations.AlterField(
            model_name='contact',
            name='car',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='cars.car',
            ),
        ),
        migrations.AlterField(
            model_name='contact',
            name='phone',
            field=models.CharField(blank=True, max_length=100),
        ),
    ]