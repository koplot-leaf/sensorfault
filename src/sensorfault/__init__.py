from .generate import temperature, vibration
from .faults import drift, stuck, dropout, inject_spike, saturate, quantize
from .filters import moving_average, remove_outliers
from .diagnose import detect_fault