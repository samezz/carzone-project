from django.db import models


class SiteSettings(models.Model):
    """Singleton edited in admin — header, footer, and page copy."""

    company_name = models.CharField(max_length=120, default='Carzone Corp.')
    phone = models.CharField(max_length=60, default='+46 42-634-7071')
    email = models.EmailField(default='contact@carzone.com')
    hours = models.CharField(
        max_length=120,
        default='Mon - Sun: 8:00am - 6:00pm',
    )
    fax = models.CharField(max_length=60, blank=True)
    website = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    google_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    about_heading = models.CharField(
        max_length=200,
        default='Welcome to Car Zone',
    )
    about_text = models.TextField(
        default=(
            'Carzone is your trusted local dealership. Browse our inventory online, '
            'schedule a test drive, and get transparent pricing from our team.'
        ),
    )
    section_tagline = models.CharField(
        max_length=255,
        default='Quality vehicles and friendly service — explore our inventory today.',
    )

    class Meta:
        verbose_name = 'Site settings'
        verbose_name_plural = 'Site settings'

    def __str__(self) -> str:
        return self.company_name

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Team(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')
    facebook_link = models.URLField(max_length=255)
    twitter_link = models.URLField(max_length=255)
    google_plus_link = models.URLField(max_length=255)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f'{self.first_name} {self.last_name}'


class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    icon_class = models.CharField(
        max_length=80,
        default='flaticon-support-2',
        help_text='Theme icon class, e.g. flaticon-speed',
    )
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ('sort_order', 'id')

    def __str__(self) -> str:
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    phone = models.CharField(max_length=50, blank=True)
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_date',)

    def __str__(self) -> str:
        return f'{self.subject} — {self.email}'