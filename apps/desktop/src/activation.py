"""Pure desktop activation state machine for R066.

The state machine is independent of a GUI toolkit and OS-specific shortcut
library so it can be tested before the Tauri shell is integrated.
"""

from __future__ import annotations

from enum import StrEnum


class DesktopState(StrEnum):
    HIDDEN = "hidden"
    HUD_VISIBLE = "hud_visible"
    EMERGENCY_STOPPED = "emergency_stopped"


class ActivationEvent(StrEnum):
    TRAY_OPEN = "tray_open"
    GLOBAL_SHORTCUT = "global_shortcut"
    HUD_CLOSE = "hud_close"
    EMERGENCY_STOP = "emergency_stop"
    RESET = "reset"


class DesktopActivation:
    def __init__(self) -> None:
        self._state = DesktopState.HIDDEN

    @property
    def state(self) -> DesktopState:
        return self._state

    def dispatch(self, event: ActivationEvent) -> DesktopState:
        if event is ActivationEvent.EMERGENCY_STOP:
            self._state = DesktopState.EMERGENCY_STOPPED
        elif self._state is DesktopState.EMERGENCY_STOPPED:
            if event is ActivationEvent.RESET:
                self._state = DesktopState.HIDDEN
        elif event in (ActivationEvent.TRAY_OPEN, ActivationEvent.GLOBAL_SHORTCUT):
            self._state = DesktopState.HUD_VISIBLE
        elif event is ActivationEvent.HUD_CLOSE:
            self._state = DesktopState.HIDDEN
        return self._state
