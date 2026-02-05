"""
This is the file to include the basic equations for the CMOS transistor
"""
from typing import Optional

import numpy as np
from scipy.constants import k,e, epsilon_0
from enum import Enum
from dataclasses import dataclass



class Material(Enum):
    SILICON = "Si"
    SILICON_GERMANIUM = "SiGe"
    GALLIUM_ARSENIDE = "GaAs"
    # Add more materials as needed



def intrinsic_carrier_density_cm3(material: Material, temperature_k: float) -> float:

    if material == Material.SILICON:

        def eg_si(temp):
            # bandgap in eV
            return 1.17 - (4.73e-4 * temp ** 2) / (temp + 636)


        eg = eg_si(temperature_k) * e  # convert eV → Joules
        ncnv_sqrt_300 = 1.6e19  # sqrt(Nc Nv) at 300K in cm^-3 (approx)

        return ncnv_sqrt_300 * (temperature_k / 300) ** 1.5 * np.exp(-eg / (2 * k * temperature_k))
    else:
        return 0.0  # Placeholder for other materials




class DeviceType(Enum):
    NMOS = "NMOS"
    PMOS = "PMOS"

@dataclass(frozen=True)
class DeviceParams:
    device_type: DeviceType
    doping_density_cm3: float
    gate_length_um: float
    device_width_um: float
    oxide_thickness_nm: float
    oxide_epsilon_rel: float
    h_mobility: float
    e_mobility: float
    flatband_voltage: float
    material: Material = Material.SILICON

    def cox_f_per_um2(self) -> float:
        tox_m = self.oxide_thickness_nm * 1e-9
        eps_ox = self.oxide_epsilon_rel * epsilon_0

        return (10**-12) * eps_ox / tox_m

    def phi_f_v(self, temperature_k: float) -> float:
        # phi_f = (kT/q) ln(NA/ni)
        # Note: using cm^-3 ratio, units cancel in the log.
        ni_cm3 = intrinsic_carrier_density_cm3(material=self.material, temperature_k=temperature_k)
        return (k * temperature_k / e) * np.log(self.doping_density_cm3 / ni_cm3)

    def gamma_v_sqrtv(self) -> float:
        # gamma = sqrt(2 q eps_si NA) / Cox
        eps_si = 11.7 * epsilon_0
        na_m3 = self.doping_density_cm3 * 1e6  # cm^-3 -> m^-3
        return np.sqrt(2 * e * eps_si * na_m3) / self.cox_f_per_um2()

    def vt0_v(self,temperature_k: float) -> float:
        # Vt0 = V_FB + 2*phi_f + gamma*sqrt(2*phi_f)
        phi_f = self.phi_f_v(temperature_k=temperature_k)
        gamma = self.gamma_v_sqrtv()
        return self.flatband_voltage + 2 * phi_f + gamma * np.sqrt(2 * phi_f)


#TODO: Add temperature as parameter and it should calculate the silicon intrinsic charge
# density by using the temperature analytically, from bandgap Nc,Nv
class Transistor:
    """
    MOS transistor with fixed physical parameters and mutable bias state
    """
    def __init__(self, params: DeviceParams,temperature_k:float=300.0):
        if not isinstance(params.device_type, DeviceType):
            raise TypeError("device_type must be DeviceType Enum")

        self.params = params

        # Derived threshold at VSB=0 (auto-calculated)
        self.Vt0 = params.vt0_v(temperature_k=temperature_k)

        # Biases (not set at construction)
        self.vg: Optional[float] = None
        self.vd: Optional[float] = None
        self.vs: Optional[float] = None
        self.vb: Optional[float] = None

        self.id: Optional[float] = None
        self.ig: Optional[float] = None
        self.vth : Optional[float] = None



    def set_bias(self, vg, vd, vs=0.0, vb=0.0):
        self.vg = vg
        self.vd = vd
        self.vs = vs
        self.vb = vb

    def calculate_drain_current(self,temperature_k:float=300.0):

        vds = self.vd - self.vs
        print(f"vds = {vds} ")
        vgs = self.vg - self.vs
        print(f"vgs = {vgs} ")
        self.vth = self.params.vt0_v(temperature_k=temperature_k)
        print(f"vth = {self.vth} ")

        if vgs > self.vth:
            ## Consider the normalization with the device width and area


            id_multiplier = (self.params.e_mobility * self.params.cox_f_per_um2() *
                             self.params.device_width_um/self.params.gate_length_um)
            lamd = 0
            channel_length_multiplier = 1 + lamd * vds


            if vgs > self.vth:
            # The drain current in the ON state
                if vds < vgs-self.vth:
                # Drain current in the linear region

                    self.id = (id_multiplier*channel_length_multiplier*(vgs - self.vth)*vds - 0.5*vds**2)
                else:
                # Drain current in the saturation region
                    self.id = 0.5*id_multiplier * channel_length_multiplier * (vgs - self.vth)**2
            else:
            # Subthreshold voltage current
                self.id = 0

print(epsilon_0)