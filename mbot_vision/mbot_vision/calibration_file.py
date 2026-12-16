"""Pick this robot's camera calibration."""

import os
import socket

from ament_index_python.packages import get_package_share_directory


def camera_info_url():
    """calibration/<hostname>.yaml if this robot has one, else calibration/ost.yaml."""
    folder = os.path.join(get_package_share_directory('mbot_vision'), 'calibration')
    own = os.path.join(folder, socket.gethostname() + '.yaml')
    return 'file://' + (own if os.path.isfile(own) else os.path.join(folder, 'ost.yaml'))
