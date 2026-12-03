# ISM Joystick / Game Port

[#20](https://github.com/squirelworks/international-squirrel-machines/issues/20) tracks a host-visible game controller. The initial reference normalizes calibrated analog samples for use by a future host adapter. The controller transport, electrical interface, button layout, and report descriptor remain open.

For each axis, record the observed minimum, resting center, maximum, and a deadzone in raw counts. Configure inversion per axis where needed. Values outside calibration clamp to the endpoints. The two sides scale independently to account for asymmetric travel. The closed deadzone interval maps to zero, with the remaining travel mapping linearly to the endpoints.

```python
from joystick.axis_calibration import AxisCalibration

horizontal = AxisCalibration(minimum=120, center=480, maximum=910, deadzone=20)
assert horizontal.normalize(490) == 0.0
assert horizontal.normalize(910) == 1.0
```
