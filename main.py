import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
_linkerbot_path = PROJECT_ROOT / "prompt_version" / "vendor"
if str(_linkerbot_path) not in sys.path:
    sys.path.insert(0, str(_linkerbot_path))

from PySide6.QtWidgets import QApplication

from app.ui.main_window import MainWindow


def main() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

# main.py 本身不负责控制机械手，
# 它只是先把项目代码和本地 SDK 放进 Python 能找到的位置，
# 然后创建并显示 PySide6 桌面窗口。
# 真正控制 O6 的代码，
# 应该在 app 里面某些模块里再去 from linkerbot import O6。