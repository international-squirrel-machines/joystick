"""Normalize raw joystick samples against per-axis calibration."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AxisCalibration:
    minimum: int
    center: int
    maximum: int
    deadzone: int = 0
    inverted: bool = False

    def __post_init__(self):
        if any(type(value) is not int for value in (
            self.minimum, self.center, self.maximum, self.deadzone
        )) or type(self.inverted) is not bool:
            raise ValueError("calibration points and deadzone must be integers; inverted must be boolean")
        if not self.minimum < self.center < self.maximum:
            raise ValueError("calibration requires minimum < center < maximum")
        if not 0 <= self.deadzone < min(self.center - self.minimum, self.maximum - self.center):
            raise ValueError("deadzone must leave a usable range on each side")

    def normalize(self, sample: int) -> float:
        if type(sample) is not int:
            raise ValueError("axis sample must be an integer")
        sample = max(self.minimum, min(sample, self.maximum))
        low = self.center - self.deadzone
        high = self.center + self.deadzone
        if sample < low:
            value = (sample - low) / (low - self.minimum)
        elif sample > high:
            value = (sample - high) / (self.maximum - high)
        else:
            return 0.0
        return -value if self.inverted else value
