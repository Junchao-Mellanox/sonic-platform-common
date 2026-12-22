import pytest

from sonic_platform_base.cable_cartridge_base import CableCartridgeBase


class TestCableCartridgeBase:
    def test_device_type(self):
        assert CableCartridgeBase.DEVICE_TYPE == "cable_cartridge"

    def test_unimplemented_methods(self):
        cartridge = CableCartridgeBase()
        for method in (
            "get_name",
            "get_presence",
            "get_model",
            "get_serial",
            "get_revision",
            "get_status",
            "get_position_in_parent",
            "is_replaceable",
            "get_slot",
            "get_tray",
            "get_manufacture_date",
        ):
            with pytest.raises(NotImplementedError):
                getattr(cartridge, method)()
