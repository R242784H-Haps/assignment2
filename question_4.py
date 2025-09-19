# Dog class
class Dog:
    def make_sound(self):
        return "Woof! Woof!"


# Cat class
class Cat:
    def make_sound(self):
        return "Meow!"


# Function that works with any object that has make_sound()
def process_sound(sound_object):
    print(sound_object.make_sound())


# Example usage
dog = Dog()
cat = Cat()

process_sound(dog)  # Output: Woof! Woof!
process_sound(cat)  # Output: Meow!
