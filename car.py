class Car:
    def __init__(self, license_plate: str, model: str, latitude: float, longitude: float):
        self.license_plate = license_plate
        self.model = model
        self.latitude = latitude
        self.longitude = longitude
        self.is_available = True
