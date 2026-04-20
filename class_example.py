print("class")
class Animal:
    no_of_legs = 4;
    can_walk = 'yes'

    def noise(self,sound): # self is the keyword
        print("sound:", sound)

#object of the class
obj_Animal = Animal();
obj_Animal.noise("Roar");
print(obj_Animal.no_of_legs);

obj_Animal2 = Animal();
obj_Animal2.noise("neigh");
print(obj_Animal2.can_walk);