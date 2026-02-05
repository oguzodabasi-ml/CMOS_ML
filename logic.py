"""
The structure of the code

Transistor is an object

###############################################################################################################

Threshold voltage depends on many parameters, some of them are device properties, others can change based on the
environment. Therefore, threshold method belongs to transistor object but also needs to get environment parameters
Device related parameters:
    Device doping density,
    flatband voltage,
    oxide thickness
    oxide dielectric constant
    oxide bulk trap density [default 0]
    oxide bulk trap type [default acceptor]
    interface trap density [default 0]
    interface trap type [default acceptor]

Environment related parameters:
    intrinsic carrier concentration of Si (temperature dependent)

Intrinsic carrier concentration function:
    Parameters: Material (Si, SiGe eg.), temperature
    This should return the ni
##############################################################################################################3

Transistor Drain Current depends on many parameters
Device related parameters:
        Device width
        Gate length
        threshold voltage
        mobility
        oxide capacitance
        device type (NMOS/PMOS)
        doping density

Environment related parameters:

    mobility (temperature and doping dependent)


Mobility function:
    This should be more like a lookup table
    Inputs are material type, doping type, doping density, temperature (assuming isotropic mobility)



"""




