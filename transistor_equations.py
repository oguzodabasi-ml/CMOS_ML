"""
This is the file to include the basic equations for the CMOS transistor
"""
from typing import Optional

from scipy.constants import k,e, epsilon_0
from enum import Enum
from dataclasses import dataclass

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
    oxide_epsilon: float
    mobility: float
    flatband_voltage: float

    def cox_F_per_m2(self) -> float:
        tox_m = self.oxide_thickness_nm * 1e-9
        eps_ox = self.oxide_epsilon_rel * epsilon_0
        return eps_ox / tox_m

    def phi_f_V(self) -> float:
        # phi_f = (kT/q) ln(NA/ni)
        # Note: using cm^-3 ratio, units cancel in the log.
        return (k * self.temperature_K / e) * np.log(self.doping_density_cm3 / self.ni_cm3)

    def gamma_V_sqrtV(self) -> float:
        # gamma = sqrt(2 q eps_si NA) / Cox
        eps_si = 11.7 * epsilon_0
        NA_m3 = self.doping_density_cm3 * 1e6  # cm^-3 -> m^-3
        return np.sqrt(2 * e * eps_si * NA_m3) / self.cox_F_per_m2()

    def vt0_V(self) -> float:
        # Vt0 = V_FB + 2*phi_f + gamma*sqrt(2*phi_f)
        phi_f = self.phi_f_V()
        gamma = self.gamma_V_sqrtV()
        return self.flatband_voltage + 2 * phi_f + gamma * np.sqrt(2 * phi_f)


#TODO: Add temperature as parameter and it should calculate the silicon intrinsic charge
# density by using the temperature analytically, from bandgap Nc,Nv
class Transistor:
    """
    MOS transistor with fixed physical parameters and mutable bias state
    """
    def __init__(self, params: DeviceParams):
        if not isinstance(params.device_type, DeviceType):
            raise TypeError("device_type must be DeviceType Enum")

        self.params = params

        # Derived threshold at VSB=0 (auto-calculated)
        self.Vt0 = params.vt0_V()

        # Biases (not set at construction)
        self.Vg: Optional[float] = None
        self.Vd: Optional[float] = None
        self.Vs: Optional[float] = None
        self.Vb: Optional[float] = None

    def set_bias(self, vg, vd, vs=0.0, vb=0.0):
        self.vg = vg
        self.vd = vd
        self.vs = vs
        self.vb = vb



