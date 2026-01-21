from animals import Dog, Cat, Animal

def main():
    animals = [Dog(), Cat()]

    print("--- Polymorphism Test ---")
    
    for animal in animals:
        if isinstance(animal, Animal):
            print(f"{animal.__class__.__name__} says: {animal.speak()}")
        else:
            print("Object is not an animal")

if __name__ == "__main__":
    main()