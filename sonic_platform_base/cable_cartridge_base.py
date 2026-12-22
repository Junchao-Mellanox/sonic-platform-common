"""
    cable_cartridge_base.py

    Base class for implementing a platform-specific class with which
    to interact with a passive rack cable cartridge in SONiC.
"""

from . import device_base


class CableCartridgeBase(device_base.DeviceBase):
    """
    Base class for interfacing with a passive rack cable cartridge.
    """
    # Device type definition. Note, this is a constant.
    DEVICE_TYPE = "cable_cartridge"

    def get_slot(self):
        """
        Retrieves the physical slot identifier of the cable cartridge.

        Returns:
            A string representing the slot identifier, or 'N/A' if not available
        """
        raise NotImplementedError

    def get_tray(self):
        """
        Retrieves the switch tray identifier of the cable cartridge.

        Returns:
            A string representing the tray identifier, or 'N/A' if not available
        """
        raise NotImplementedError

    def get_manufacture_date(self):
        """
        Retrieves the manufacturing date/time of the cable cartridge.

        Returns:
            A string representing the manufacturing date/time
            (e.g. 'MM/DD/YY - HH:MM:SS'), or 'N/A' if not available
        """
        raise NotImplementedError
