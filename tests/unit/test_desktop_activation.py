import unittest

from apps.desktop.src.activation import ActivationEvent, DesktopActivation, DesktopState


class DesktopActivationTests(unittest.TestCase):
    def test_tray_and_shortcut_open_the_hud(self) -> None:
        activation = DesktopActivation()
        self.assertEqual(activation.dispatch(ActivationEvent.TRAY_OPEN), DesktopState.HUD_VISIBLE)
        self.assertEqual(activation.dispatch(ActivationEvent.HUD_CLOSE), DesktopState.HIDDEN)
        self.assertEqual(
            activation.dispatch(ActivationEvent.GLOBAL_SHORTCUT), DesktopState.HUD_VISIBLE
        )

    def test_emergency_stop_overrides_visibility(self) -> None:
        activation = DesktopActivation()
        activation.dispatch(ActivationEvent.GLOBAL_SHORTCUT)
        self.assertEqual(activation.dispatch(ActivationEvent.EMERGENCY_STOP), DesktopState.EMERGENCY_STOPPED)
        self.assertEqual(activation.dispatch(ActivationEvent.HUD_CLOSE), DesktopState.EMERGENCY_STOPPED)

    def test_reset_is_the_only_way_out_of_emergency_stop(self) -> None:
        activation = DesktopActivation()
        activation.dispatch(ActivationEvent.EMERGENCY_STOP)
        activation.dispatch(ActivationEvent.TRAY_OPEN)
        self.assertEqual(activation.state, DesktopState.EMERGENCY_STOPPED)
        self.assertEqual(activation.dispatch(ActivationEvent.RESET), DesktopState.HIDDEN)


if __name__ == "__main__":
    unittest.main()
