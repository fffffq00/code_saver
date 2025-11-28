# fmt: off
import sys
from pathlib import Path
__package__ = "code_saver"
PACKAGE_PARENT_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(PACKAGE_PARENT_DIR)) if str(PACKAGE_PARENT_DIR) not in sys.path else None

from .code_saver import save_code_snapshot
from .asynico_tools import threaded
@threaded
def save_code_snapshot_threaded(*args, **kwargs):
    return save_code_snapshot(*args, **kwargs)
