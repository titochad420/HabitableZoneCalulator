import Config_Var as Config
import math

def Func_STypeHabSeperateSimple(): #will run if seperation is far enough
    try:
        Config.STypea_InnerBandLib = (math.sqrt(Config.Lm1/1.50))
        Config.STypea_InnerBandTory = (math.sqrt(Config.Lm1/1.10))
        Config.STypea_Earthesque = (math.sqrt(Config.Lm1/1.00))
        Config.STypea_OuterPoint = (math.sqrt(Config.Lm1/0.53))
        
        Config.STypeb_InnerBandLib = (math.sqrt(Config.Lm2/1.50))
        Config.STypeb_InnerBandTory = (math.sqrt(Config.Lm2/1.10))
        Config.STypeb_Earthesque = (math.sqrt(Config.Lm2/1.00))
        Config.STypeb_OuterPoint = (math.sqrt(Config.Lm2/0.53))
        # this could be optimised more but too bad! programs like these are childs play for even a toaster

    except ValueError:
        print("Invalid luminosity value for S-type habitable zone calculation")

def Func_STypeHabSeperate(angle_degrees):
    """Calculate instantaneous flux boundaries at an angle from the companion."""
    values = (Config.Lm1, Config.Lm2, Config.seperation, angle_degrees)
    if any(not isinstance(value, (int, float)) or not math.isfinite(value) for value in values):
        raise ValueError("Luminosities, separation and angle must be finite numbers")
    if Config.Lm1 <= 0 or Config.Lm2 <= 0 or Config.seperation <= 0:
        raise ValueError("Luminosities and separation must be positive")

    angle = math.radians(angle_degrees)
    limits = (1.50, 1.10, 1.00, 0.53)
    a = [_distance_for_flux(Config.Lm1, Config.Lm2, Config.seperation, angle, limit) for limit in limits]
    b = [_distance_for_flux(Config.Lm2, Config.Lm1, Config.seperation, angle, limit) for limit in limits]
    (Config.STypea_InnerBandLib, Config.STypea_InnerBandTory,
    Config.STypea_Earthesque, Config.STypea_OuterPoint) = a
    (Config.STypeb_InnerBandLib, Config.STypeb_InnerBandTory,
    Config.STypeb_Earthesque, Config.STypeb_OuterPoint) = b

def Func_STypeHabClosestapproachSepb():
    try:
        Config.SType_Closestapproach = Config.seperation - (Config.STypea_OuterPoint + Config.STypeb_OuterPoint)
        if Config.SType_Closestapproach < 0:
            Config.Overlap = abs(Config.SType_Closestapproach)
        else:
            Config.Overlap = 0
    except (AttributeError, TypeError, ValueError):
        print("Invalid separation or outer-point values for S-type closest approach calculation")


def Func_STypeHabClosestapproachSep():
    try:
        Config.SType_Closestapproach = Config.seperation - (Config.STypea_OuterPoint + Config.STypeb_OuterPoint)
        if Config.SType_Closestapproach < 0:
            Config.Overlap = abs(Config.SType_Closestapproach)
        else:
            Config.Overlap = 0
         
    except ValueError:
        print("Invalid separation value for S-type closest approach calculation")

def Func_AdvancedSTypeHabitableZone():
    """Calculate S-type boundaries using Config.SType_angle_degrees."""
    def _polynomial_roots_between_zero_and_one(coefficients):
        """Find real roots by bisecting between the polynomial's stationary points."""
        while len(coefficients) > 1 and coefficients[-1] == 0:
            coefficients = coefficients[:-1]
        if len(coefficients) == 1:
            return []
        if len(coefficients) == 2:
            root = -coefficients[0] / coefficients[1]
            return [root] if 0 < root < 1 else []

        def evaluate(x):
            value = 0.0
            for coefficient in reversed(coefficients):
                value = value * x + coefficient
            return value

        derivative = [i * coefficients[i] for i in range(1, len(coefficients))]
        points = [0.0] + _polynomial_roots_between_zero_and_one(derivative) + [1.0]
        roots = []
        for left, right in zip(points, points[1:]):
            left_value, right_value = evaluate(left), evaluate(right)
            if left > 0 and math.isclose(left_value, 0.0, abs_tol=1e-14):
                roots.append(left)
            if (left_value < 0 < right_value) or (right_value < 0 < left_value):
                for _ in range(60):
                    middle = (left + right) / 2
                    middle_value = evaluate(middle)
                    if (left_value < 0) == (middle_value < 0):
                        left, left_value = middle, middle_value
                    else:
                        right = middle
                roots.append((left + right) / 2)
        return roots


    def _distance_for_flux(host, companion, separation, angle, target_flux):
        if companion == 0:
            return math.sqrt(host / target_flux)

        # Substituting t = r / (r + separation) into the combined-flux equation
        # gives this quartic, with all positive distances mapped into (0, 1).
        k = 2 * (1 + math.cos(angle))
        scaled_flux = target_flux * separation ** 2
        coefficients = [
            -host,
            (k + 2) * host,
            scaled_flux - (3 * k + 1) * host - companion,
            -k * scaled_flux + 3 * k * host + 2 * companion,
            k * scaled_flux - k * host - companion,
        ]
        scale = max(abs(coefficient) for coefficient in coefficients)
        roots = _polynomial_roots_between_zero_and_one([c / scale for c in coefficients])
        for root in roots:
            distance = separation * root / (1 - root)
            companion_distance_squared = (
                (distance - separation * math.cos(angle)) ** 2
                + (separation * math.sin(angle)) ** 2
            )
            if companion_distance_squared == 0:
                continue
            flux = host / distance ** 2 + companion / companion_distance_squared
            if math.isclose(flux, target_flux, rel_tol=1e-7):
                return distance
        raise ValueError("Could not find a distance for the requested flux")

    angle_degrees = Config.SType_angle_degrees
    values = (Config.Lm1, Config.Lm2, Config.seperation, angle_degrees)
    if any(not isinstance(value, (int, float)) or not math.isfinite(value) for value in values):
        raise ValueError("Luminosities, separation and Config.SType_angle_degrees must be finite numbers")
    if Config.Lm1 <= 0 or Config.Lm2 <= 0 or Config.seperation <= 0:
        raise ValueError("Luminosities and separation must be positive")

    angle = math.radians(angle_degrees)
    limits = (1.50, 1.10, 1.00, 0.53)
    a = [_distance_for_flux(Config.Lm1, Config.Lm2, Config.seperation, angle, limit) for limit in limits]
    b = [_distance_for_flux(Config.Lm2, Config.Lm1, Config.seperation, angle, limit) for limit in limits]
    (Config.STypea_InnerBandLib, Config.STypea_InnerBandTory,
     Config.STypea_Earthesque, Config.STypea_OuterPoint) = a
    (Config.STypeb_InnerBandLib, Config.STypeb_InnerBandTory,
     Config.STypeb_Earthesque, Config.STypeb_OuterPoint) = b

