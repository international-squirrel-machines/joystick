# ISM Joystick / Game Port

[#20](https://github.com/squirelworks/international-squirrel-machines/issues/20) tracks a host-visible game controller. This source scaffold provides a Python reference for calibrating analog axes. The controller transport, electrical interface, button layout, and report descriptor remain open.

For each axis, record the observed minimum, resting center, maximum, and a deadzone in raw counts. Configure inversion per axis where needed. Values outside calibration clamp to the endpoints. The two sides scale independently to account for asymmetric travel. The closed deadzone interval maps to zero, with the remaining travel mapping linearly to the endpoints.

```python
from axis_calibration import AxisCalibration

horizontal = AxisCalibration(minimum=120, center=480, maximum=910, deadzone=20)
assert horizontal.normalize(490) == 0.0
assert horizontal.normalize(910) == 1.0
```

The migration source is [squirelworks/international-squirrel-machines at `1e7f6c93bb9fa88a6060b67d5cb8532861da5914`](https://github.com/squirelworks/international-squirrel-machines/tree/1e7f6c93bb9fa88a6060b67d5cb8532861da5914/joystick). CI compares the calibration module byte for byte and runs the same calibration checks against both clean checkouts.
