import sys
from pathlib import Path

PROJECT_ROOT = Path(
    __file__
).parent.parent

sys.path.append(
    str(PROJECT_ROOT)
)