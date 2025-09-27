class Superhero:
    """
    Base class for superheroes with basic attributes and methods.
    Demonstrates encapsulation and serves as parent for inheritance.
    """
    def __init__(self, name, secret_identity, power_level):
        self._name = name  # Protected attribute (encapsulation)
        self._secret_identity = secret_identity  # Protected attribute
        self._power_level = power_level  # Protected attribute

    # Getter for name (encapsulation)
    @property
    def name(self):
        return self._name

    # Setter for power_level with validation
    @property
    def power_level(self):
        return self._power_level

    @power_level.setter
    def power_level(self, value):
        if value < 0:
            raise ValueError("Power level cannot be negative")
        self._power_level = value

    # Abstract-like method for polymorphism
    def use_power(self):
        raise NotImplementedError("Each superhero must define their own power usage")

    def reveal_secret_identity(self):
        return f"{self._name}'s secret identity is {self._secret_identity}"

class FireHero(Superhero):
    """A superhero with fire-based powers, inheriting from Superhero."""
    def __init__(self, name, secret_identity, power_level, flame_intensity):
        super().__init__(name, secret_identity, power_level)
        self._flame_intensity = flame_intensity  # Additional attribute

    def use_power(self):
        return f"{self._name} unleashes a blazing inferno with {self._flame_intensity} intensity! 🔥"

    def increase_flame(self):
        self._flame_intensity += 10
        return f"{self._name}'s flame intensity increased to {self._flame_intensity}"

class FlightHero(Superhero):
    """A superhero with flight-based powers, inheriting from Superhero."""
    def __init__(self, name, secret_identity, power_level, max_altitude):
        super().__init__(name, secret_identity, power_level)
        self._max_altitude = max_altitude  # Additional attribute

    def use_power(self):
        return f"{self._name} soars to {self._max_altitude} feet in the sky! ✈️"

    def climb_higher(self):
        self._max_altitude += 1000
        return f"{self._name}'s max altitude increased to {self._max_altitude} feet"

# Demonstration of the classes
def main():
    try:
        # Create instances of different superheroes
        blaze = FireHero("Blaze", "John Smith", 85, 100)
        skyrocket = FlightHero("Skyrocket", "Jane Doe", 90, 30000)

        # Demonstrate polymorphism with use_power()
        heroes = [blaze, skyrocket]
        print("Superheroes in action:")
        for hero in heroes:
            print(hero.use_power())

        # Demonstrate other methods and encapsulation
        print("\nAdditional actions:")
        print(blaze.reveal_secret_identity())
        print(blaze.increase_flame())
        print(skyrocket.reveal_secret_identity())
        print(skyrocket.climb_higher())

        # Demonstrate power_level setter with validation
        print(f"\nOriginal power level for {blaze.name}: {blaze.power_level}")
        blaze.power_level = 95
        print(f"Updated power level for {blaze.name}: {blaze.power_level}")

        # This would raise an error
        # blaze.power_level = -10  # Uncomment to test ValueError

    except ValueError as e:
        print(f"Error: {e}")
    except NotImplementedError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()