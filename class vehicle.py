class vehicle:
    
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage
model1x=vehicle(240,10)
print("Model max speed is:",model1x.max_speed)
print("Model mileage is:",model1x.mileage)