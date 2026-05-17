import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from faker import Faker
from medical_auth.models import Patient, Doctor, Appointment

class Command(BaseCommand):
    help = 'Генерация 1000+ случайных записей для тестирования пагинации, поиска и графиков'

    def handle(self, *args, **options):
        fake = Faker(['ru_RU'])
        self.stdout.write("Очистка старых данных приемов и пациентов...")
        Appointment.objects.all().delete()
        Patient.objects.all().delete()

        self.stdout.write("Начало генерации новых данных...")

        specialties = ['Терапевт', 'Кардиолог', 'Хирург', 'Педиатр', 'Невролог']
        doctors = list(Doctor.objects.all())
        
        if not doctors:
            for i in range(5):
                user, _ = User.objects.get_or_create(
                    username=f"doctor_{random.randint(1000, 9999)}",
                    defaults={'last_name': fake.last_name(), 'first_name': fake.first_name()}
                )
                doctor, _ = Doctor.objects.get_or_create(user=user, specialty=random.choice(specialties))
                doctors.append(doctor)

        appointments_to_create = []
        statuses = ['pending', 'completed', 'cancelled']

        for _ in range(1050):
            iin = "".join([str(random.randint(0, 9)) for _ in range(12)])
            
            patient, _ = Patient.objects.get_or_create(
                iin=iin,
                defaults={
                    'fullname': fake.name(),
                    'phone': fake.phone_number()
                }
            )

            appointment = Appointment(
                patient=patient,
                doctor=random.choice(doctors),
                date=fake.date_time_between(start_date='-30d', end_date='+30d', tzinfo=timezone.get_current_timezone()),
                status=random.choices(statuses, weights=[30, 50, 20])[0]
            )
            appointments_to_create.append(appointment)

        Appointment.objects.bulk_create(appointments_to_create)
        self.stdout.write(self.style.SUCCESS(f"Успешно создано {Appointment.objects.count()} приемов!"))