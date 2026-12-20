from pathlib import Path

from django.core.files import File
from django.core.management.base import BaseCommand, CommandError

from cars.models import Car

DEFAULT_PHOTOS_DIR = Path(
    r"F:\Downloaded\Programing\4 - PYTHON"
    r"\Build-Python-Django-Real Project-Django-Web-Development"
    r"\car-photos"
)

# Folder names must match subdirectories under car-photos (course bundle).
CAR_SPECS = [
    {
        "folder": "2017 Ferrari 488 GTB",
        "price": "249995.00",
        "city": "Miami",
        "state": "FL",
        "model": "488 GTB",
        "color": "Rosso Corsa Red",
        "condition": "Excellent",
        "body_style": "Coupe",
        "engine": "3.9L Twin-Turbo V8",
        "transmission": "7-Speed Automatic",
        "miles": 8420,
        "mileage": 14,
        "doors": 2,
        "passengers": 2,
        "vin_number": "ZFF79ALA4H0218391",
        "fuel_type": "Gasoline",
        "number_of_owners": 1,
        "is_featured": True,
        "interior": "Black",
        "features": [
            "Cruise Control",
            "Air Conditioning",
            "Reversing Camera",
            "Bluetooth Handset",
            "Direct Fuel Injection",
        ],
        "description": (
            "<p>Low-mileage 488 GTB with carbon ceramic brakes, "
            "lift system, and full service history. Stunning throughout.</p>"
        ),
    },
    {
        "folder": "2017 Ford Edge",
        "price": "24990.00",
        "city": "Dallas",
        "state": "TX",
        "model": "Edge",
        "color": "Magnetic Metallic",
        "condition": "Very Good",
        "body_style": "SUV",
        "engine": "2.0L EcoBoost I4",
        "transmission": "6-Speed Automatic",
        "miles": 45600,
        "mileage": 22,
        "doors": 4,
        "passengers": 5,
        "vin_number": "2FMPK4J94HBB28461",
        "fuel_type": "Gasoline",
        "number_of_owners": 1,
        "is_featured": False,
        "interior": "Black",
        "features": [
            "Cruise Control",
            "Airbags",
            "Air Conditioning",
            "Power Steering",
            "Bluetooth Handset",
        ],
        "description": (
            "<p>One-owner SEL AWD with panoramic roof, heated seats, "
            "and blind-spot monitoring. Clean Carfax.</p>"
        ),
    },
    {
        "folder": "2017 Ford F-250 Super Duty",
        "price": "48950.00",
        "city": "Phoenix",
        "state": "AZ",
        "model": "F-250 Super Duty",
        "color": "Oxford White",
        "condition": "Good",
        "body_style": "Pickup",
        "engine": "6.7L Power Stroke V8 Turbo Diesel",
        "transmission": "6-Speed Automatic",
        "miles": 62400,
        "mileage": 18,
        "doors": 4,
        "passengers": 5,
        "vin_number": "1FT7W2BT5HEB90142",
        "fuel_type": "Diesel",
        "number_of_owners": 2,
        "is_featured": True,
        "interior": "Gray",
        "features": [
            "Cruise Control",
            "Airbags",
            "Air Conditioning",
            "Alarm System",
            "Power Steering",
        ],
        "description": (
            "<p>Lariat crew cab with FX4 off-road package, towing package, "
            "and bed liner. Ready for work or weekend hauling.</p>"
        ),
    },
    {
        "folder": "2017 Jaguar F-PACE",
        "price": "32995.00",
        "city": "Atlanta",
        "state": "GA",
        "model": "F-PACE",
        "color": "Santorini Black",
        "condition": "Excellent",
        "body_style": "SUV",
        "engine": "3.0L Supercharged V6",
        "transmission": "8-Speed Automatic",
        "miles": 38200,
        "mileage": 20,
        "doors": 4,
        "passengers": 5,
        "vin_number": "SADCK2GX4HA123456",
        "fuel_type": "Gasoline",
        "number_of_owners": 1,
        "is_featured": False,
        "interior": "Brown",
        "features": [
            "Seat Heating",
            "ParkAssist",
            "Reversing Camera",
            "Audio Interface",
            "Auto Start/Stop",
        ],
        "description": (
            "<p>35t Prestige with Meridien audio, navigation, and "
            "adaptive cruise. Premium lease return.</p>"
        ),
    },
    {
        "folder": "2018 Toyota 4Runner",
        "price": "36980.00",
        "city": "Denver",
        "state": "CO",
        "model": "4Runner",
        "color": "Magnetic Gray Metallic",
        "condition": "Very Good",
        "body_style": "SUV",
        "engine": "4.0L V6",
        "transmission": "5-Speed Automatic",
        "miles": 52100,
        "mileage": 17,
        "doors": 4,
        "passengers": 7,
        "vin_number": "JTEBU5JR7J5548721",
        "fuel_type": "Gasoline",
        "number_of_owners": 1,
        "is_featured": True,
        "interior": "Black",
        "features": [
            "Cruise Control",
            "Airbags",
            "Air Conditioning",
            "Reversing Camera",
            "Bluetooth Handset",
        ],
        "description": (
            "<p>TRD Off-Road with running boards, roof rack, and "
            "all-terrain tires. Non-smoker, garage kept.</p>"
        ),
    },
    {
        "folder": "2018 Toyota Corolla",
        "price": "15995.00",
        "city": "Seattle",
        "state": "WA",
        "model": "Corolla",
        "color": "Super White",
        "condition": "Good",
        "body_style": "Sedan",
        "engine": "1.8L I4",
        "transmission": "CVT",
        "miles": 61200,
        "mileage": 32,
        "doors": 4,
        "passengers": 5,
        "vin_number": "2T1BURHE0JC987654",
        "fuel_type": "Gasoline",
        "number_of_owners": 2,
        "is_featured": False,
        "interior": "Gray",
        "features": [
            "Cruise Control",
            "Airbags",
            "Air Conditioning",
            "Bluetooth Handset",
            "Wind Deflector",
        ],
        "description": (
            "<p>LE trim with Toyota Safety Sense, backup camera, "
            "and excellent fuel economy. Ideal daily driver.</p>"
        ),
    },
]

PHOTO_FIELDS = ("photo", "photo_1", "photo_2", "photo_3", "photo_4")


class Command(BaseCommand):
    help = "Load the six course demo cars and attach photos from the car-photos folder."

    def add_arguments(self, parser):
        parser.add_argument(
            "--photos-dir",
            type=Path,
            default=DEFAULT_PHOTOS_DIR,
            help="Path to the course car-photos directory.",
        )
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Delete existing Car rows before importing.",
        )

    def handle(self, *args, **options):
        photos_root: Path = options["photos_dir"]
        if not photos_root.is_dir():
            raise CommandError(f"Photos directory not found: {photos_root}")

        if options["clear"]:
            deleted, _ = Car.objects.all().delete()
            self.stdout.write(f"Removed {deleted} existing car(s).")

        created = 0
        for spec in CAR_SPECS:
            folder = photos_root / spec["folder"]
            if not folder.is_dir():
                raise CommandError(f"Missing car folder: {folder}")

            image_paths = sorted(
                p
                for p in folder.iterdir()
                if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png"}
            )
            if not image_paths:
                raise CommandError(f"No images in {folder}")

            year = int(spec["folder"][:4])
            title = spec["folder"]
            fields = {k: v for k, v in spec.items() if k != "folder"}

            car = Car(year=year, title=title, **fields)

            for field_name, image_path in zip(PHOTO_FIELDS, image_paths):
                with image_path.open("rb") as image_file:
                    getattr(car, field_name).save(
                        image_path.name, File(image_file), save=False
                    )

            car.save()
            created += 1
            self.stdout.write(self.style.SUCCESS(f"Created: {title}"))

        self.stdout.write(self.style.SUCCESS(f"Done. {created} car(s) in admin."))