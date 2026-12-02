from .models import CarMake, CarModel


def initiate():
    if CarMake.objects.exists() or CarModel.objects.exists():
        return

    make_data = [
        {"name": "Nissan", "description": "Great cars. Japanese technology"},
        {"name": "Mercedes", "description": "Great cars. German technology"},
        {"name": "Audi", "description": "Great cars. German technology"},
        {"name": "Kia", "description": "Great cars. Korean technology"},
        {"name": "Toyota", "description": "Great cars. Japanese technology"},
    ]

    car_make_instances = []
    for item in make_data:
        car_make_instances.append(CarMake.objects.create(**item))

    model_data = [
        {"name": "Pathfinder", "type": "SUV", "year": 2023, "car_make": 
         car_make_instances[0]},
        {"name": "Qashqai", "type": "SUV", "year": 2023, "car_make": 
         car_make_instances[0]},
        {"name": "C-Class", "type": "Sedan", "year": 2023, "car_make": 
         car_make_instances[1]},
        {"name": "A4", "type": "Sedan", "year": 2023, "car_make": 
         car_make_instances[2]},
        {"name": "Sorento", "type": "SUV", "year": 2023, "car_make": 
         car_make_instances[3]},
        {"name": "Camry", "type": "Sedan", "year": 2023, "car_make": 
         car_make_instances[4]},
    ]

    for item in model_data:
        CarModel.objects.create(**item)
        
