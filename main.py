# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import transistor_equations
from transistor_equations import DeviceType


def test():

    t1 = transistor_equations.Transistor(device_type=DeviceType.NMOS)
    print(t1.device_type)



















# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    test()

