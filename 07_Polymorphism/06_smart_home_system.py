from abc import ABC, abstractmethod


class Centralised_system(ABC):

    def __init__(self, device, energy):
        self.device = device
        self.energy = energy

    @abstractmethod
    def activation(self, mode):
        pass

    @abstractmethod
    def deactivation(self):
        pass


    def __add__(self, other):
        Total_energy = self.energy + other.energy

        return Total_energy

    def __eq__(self, energy):
        return self.energy == energy.energy
    
class SmartFan(Centralised_system):

        def __init__(self, device, energy):
            super().__init__(device,energy)

        def activation(self, mode):
            print(f"{self.device} activated in {mode} mode.")

        def deactivation(self):
            print(f"{self.device} Bedroom Fan deactivation.")

class SmartLight(Centralised_system):

        def __init__(self, device, energy):
            super().__init__(device,energy)

        def activation(self, mode):
            print(f"{self.device} activated in {mode} mode.")

        def deactivation(self):
            print(f"{self.device} Living Room Light deactivation.")

class SmartDoor(Centralised_system):

        def __init__(self, device, energy):
            super().__init__(device,energy)

        def activation(self, mode ):
            print(f"{self.device} activated in {mode} mode.")

        def deactivation(self):
            print(f"{self.device} Main Door locked.")


class common_controller():

     def activation_mode(self, *devices, mode = "normal"):
          for device in devices:
               device.activation(mode)


fan = SmartFan("A", 12)
light = SmartLight("B", 13)
door = SmartDoor("C", 9)

energy_total = fan + light 
are_equal = fan == light

print(energy_total)
print(are_equal)

fan.activation("Energy saving")
light.activation("Energy saving")
door.activation("Normal")

fan.deactivation()
light.deactivation()
door.deactivation()

common = common_controller()
common.activation_mode(fan, light, door, mode = "High")

     


    
        