# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import transistor_equations
from transistor_equations import DeviceType, DeviceParams, Material


def test():

    t1 = transistor_equations.Transistor(
        params = DeviceParams(
            device_type=DeviceType.NMOS,
            doping_density_cm3=1E17,
            gate_length_um=0.1,
            device_width_um=1,
            oxide_epsilon_rel=3.5,
            oxide_thickness_nm=5,
            h_mobility=100,
            e_mobility=300,
            flatband_voltage=0,
            material=Material.SILICON
        )
    )
    t1.set_bias(
        vg=2,
        vd=1,
        vs=0,
        vb=0,
    )

    t1.calculate_drain_current()
    print(t1.id)



















# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    test()

