from datetime import datetime
# RichTextField is a field that allows you to use a rich text editor in the admin panel.
from ckeditor.fields import RichTextField
from django.db import models

# MultiSelectField is a field that allows you to select multiple options from a list.
from multiselectfield import MultiSelectField


# Create your models here.

class Car(models.Model):
    state_choices = (
        ('AL', 'Alabama'),
        ('AK', 'Alaska'),
        ('AZ', 'Arizona'),
        ('AR', 'Arkansas'),
        ('CA', 'California'),
        ('CO', 'Colorado'),
        ('CT', 'Connecticut'),
        ('DE', 'Delaware'),
        ('FL', 'Florida'),
        ('GA', 'Georgia'),
        ('HI', 'Hawaii'),
        ('ID', 'Idaho'),
        ('IL', 'Illinois'),
        ('IN', 'Indiana'),
        ('IA', 'Iowa'),
        ('KS', 'Kansas'),
        ('KY', 'Kentucky'),
        ('LA', 'Louisiana'),
        ('ME', 'Maine'),
        ('MD', 'Maryland'),
        ('MA', 'Massachusetts'),
        ('MI', 'Michigan'),
        ('MN', 'Minnesota'),
        ('MS', 'Mississippi'),
        ('MO', 'Missouri'),
        ('MT', 'Montana'),
        ('NE', 'Nebraska'),
        ('NV', 'Nevada'),
        ('NH', 'New Hampshire'),
        ('NJ', 'New Jersey'),
        ('NM', 'New Mexico'),
        ('NY', 'New York'),
        ('NC', 'North Carolina'),
        ('ND', 'North Dakota'),
        ('OH', 'Ohio'),
        ('OK', 'Oklahoma'),
        ('OR', 'Oregon'),
        ('PA', 'Pennsylvania'),
        ('RI', 'Rhode Island'),
        ('SC', 'South Carolina'),
        ('SD', 'South Dakota'),
        ('TN', 'Tennessee'),
        ('TX', 'Texas'),
        ('UT', 'Utah'),
        ('VT', 'Vermont'),
        ('VA', 'Virginia'),
        ('WA', 'Washington'),
        ('WV', 'West Virginia'),
        ('WI', 'Wisconsin'),
        ('WY', 'Wyoming'),
        
    )

    year_choices = []
    for i in range(1990, datetime.now().year + 1): # from 1990 to current year , +1 because range is exclusive. which means it will not include the current year.
        year_choices.append((i, i))
    features_choices = (
        ('Cruise Control', 'Cruise Control'),
        ('Audio Interface', 'Audio Interface'),
        ('Airbags', 'Airbags'),
        ('Air Conditioning', 'Air Conditioning'),
        ('Seat Heating', 'Seat Heating'),
        ('Alarm System', 'Alarm System'),
        ('ParkAssist', 'ParkAssist'),
        ('Power Steering', 'Power Steering'),
        ('Reversing Camera', 'Reversing Camera'),
        ('Direct Fuel Injection', 'Direct Fuel Injection'),
        ('Auto Start/Stop', 'Auto Start/Stop'),
        ('Wind Deflector', 'Wind Deflector'),
        ('Bluetooth Handset', 'Bluetooth Handset'),
    )

    door_choices = (
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
        (6, '6'),
    )

    interior_choices = (
        ('Black', 'Black'),
        ('Brown', 'Brown'),
        ('Gray', 'Gray'),
        ('White', 'White'),
        ('Red', 'Red'),
        ('Blue', 'Blue'),
        ('Green', 'Green'),
    )
    

# Car Model that will be migrated to the database. this is the model that will be used to store the car information in the database.
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')
    photo_1 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_2 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_3 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_4 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)

    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.IntegerField(choices=year_choices)
    city = models.CharField(max_length=100)
    state = models.CharField(choices=state_choices, max_length=100)
    model = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    condition = models.CharField(max_length=100)
    description = RichTextField(config_name='awesome_ckeditor', blank=True)
    features = MultiSelectField(choices=features_choices, max_length=100)
    body_style = models.CharField(max_length=100)
    engine = models.CharField(max_length=100)
    transmission = models.CharField(max_length=100)
    miles = models.IntegerField()
    mileage = models.IntegerField()
    doors = models.IntegerField(choices=door_choices)
    passengers = models.IntegerField()
    vin_number = models.CharField(max_length=100)
    fuel_type = models.CharField(max_length=50)
    number_of_owners = models.IntegerField()
    is_featured = models.BooleanField(default=False)
    interior = models.CharField(
        choices=interior_choices, max_length=50, default='Black'
    )
    created_date = models.DateTimeField(default=datetime.now, blank=True)


# __str__ method is used to return a string representation of the object .e.g instead of showing car object 1, it will show the title of the object's title, like "Toyota Corolla".
    def __str__(self) -> str:
        return self.title

    @property
    def gallery_photos(self):
        images = []
        for field_name in ('photo', 'photo_1', 'photo_2', 'photo_3', 'photo_4'):
            image = getattr(self, field_name)
            if image:
                images.append(image)
        return images


