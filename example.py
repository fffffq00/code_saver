"""example.py

示例：如何使用 code_saver.save_code_snapshot 在一个临时示例项目上保存代码快照。

说明：该脚本会在临时目录中创建一个小示例项目（包含一个主脚本和几个模块/包），
然后调用 `save_code_snapshot` 将相关源码复制到快照目录中。
"""

from pathlib import Path
import sys

__package__ = "code_saver"
PACKAGE_PARENT_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(PACKAGE_PARENT_DIR)) if str(PACKAGE_PARENT_DIR) not in sys.path else None
from code_saver import save_code_snapshot


if __name__ == "__main__":
    save_code_snapshot(main_script=__file__, project_dir_path=PACKAGE_PARENT_DIR, save_dir=PACKAGE_PARENT_DIR / "tmp", verbose=False)
