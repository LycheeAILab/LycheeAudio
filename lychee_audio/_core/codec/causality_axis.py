# SPDX-License-Identifier: Apache-2.0
# Modified for LycheeAudio's audio-only inference path. See _core/NOTICE.md.
from enum import Enum


class CausalityAxis(Enum):
    """Enum for specifying the causality axis in causal convolutions."""

    NONE = None
    WIDTH = "width"
    HEIGHT = "height"
    WIDTH_COMPATIBILITY = "width-compatibility"
