import Config_Var as Config
import math

def Func_STypeHabSeperate():
    try:
        star_a_values = (
            math.sqrt(Config.Lm1 / 1.50),
            math.sqrt(Config.Lm1 / 1.10),
            math.sqrt(Config.Lm1 / 1.00),
            math.sqrt(Config.Lm1 / 0.53),
        )
        star_b_values = (
            math.sqrt(Config.Lm2 / 1.50),
            math.sqrt(Config.Lm2 / 1.10),
            math.sqrt(Config.Lm2 / 1.00),
            math.sqrt(Config.Lm2 / 0.53),
        )

        (
            Config.STypea_InnerBandLib,
            Config.STypea_InnerBandTory,
            Config.STypea_Earthesque,
            Config.STypea_OuterPoint,
        ) = star_a_values
        (
            Config.STypeb_InnerBandLib,
            Config.STypeb_InnerBandTory,
            Config.STypeb_Earthesque,
            Config.STypeb_OuterPoint,
        ) = star_b_values
        print(star_a_values)
        print(star_b_values)
        # this could be optimised more but too bad! programs like these are childs play for even a toaster

    except (TypeError, ValueError):
        print("Invalid luminosity value for S-type habitable zone calculation")

def Func_STypeHabClosestapproachSep():
    try:
        Config.SType_Closestapproach = Config.seperation - (Config.STypea_OuterPoint + Config.STypeb_OuterPoint)
        if Config.SType_Closestapproach < 0:
            Config.Overlap = abs(Config.SType_Closestapproach)
        else:
            Config.Overlap = 0
        return Config.Overlap
         
    except ValueError:
        print("Invalid separation value for S-type closest approach calculation")

    try:
        if Config.Overlap > 0:
            print(f"Overlap detected: {Config.Overlap}")
        elif Config.Overlap > abs(Config.STypea_OuterPoint - Config.STypea_InnerBandLib):
            print(f"Overlap prohibits stable habitable zone")
        else:
            pass
    except AttributeError:
        pass
        #note this is an approximation real calculation would be more complex and way out of my scope