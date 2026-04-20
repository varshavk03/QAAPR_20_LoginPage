class Car():

    def __init__(self,no_of_wheels):
        self.__no_of_wheels = no_of_wheels*10;

    def moveForward(self,carname):
        self.x=10;
        print("I am moving forward")
        print("\n");
        print("The value of x: ", self.x)

    def get_no_of_wheels(self):
        return self.__no_of_wheels;

    def set_no_of_wheels(self,no_of_wheels):
        self.__no_of_wheels = no_of_wheels;

obj_car1 = Car(4);
obj_car1.moveForward("swift");
print(obj_car1.x);
print(obj_car1.get_no_of_wheels());
