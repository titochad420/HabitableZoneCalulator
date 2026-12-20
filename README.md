This is a work in progress tool to help you figure out habitable zone of star systems including binaries.

For an instantaneous S-type estimate, run from `src/BetterApp`:

```python
import Config_Var as config
from Func_SType import Func_STypeHabSeperate

config.Lm1 = 1.0  # luminosity in solar luminosities
config.Lm2 = 0.5
config.seperation = 4.0  # current separation in AU
Func_STypeHabSeperate(90)  # angle in degrees, measured from each host toward its companion
print(config.STypea_Earthesque)  # distance from star A in AU
```

Zero degrees points toward the companion; 180 degrees points away. The same
angle is used separately around each star. Each result is the nearest distance
along that direction at which the combined instantaneous flux reaches the
existing threshold. These are bolometric estimates: they do not include stellar
spectra, orbital stability, or changes over an orbit. In particular, a
calculated distance is not necessarily a stable S-type orbit. The existing
`Func_STypeHabClosestapproachSep` is only a rough circle comparison and does not
compute the overlap of these direction-dependent boundaries.

license is cc-by-nc-sa
