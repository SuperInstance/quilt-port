"""The commands the docs tell people to run."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "src"))


def test_run_tests_py_runs_the_tests():
    out = subprocess.run([sys.executable, str(ROOT / "run_tests.py")],
                         capture_output=True, text=True, encoding="utf-8")
    assert out.returncode == 0, out.stdout + out.stderr
    assert "16/16 tests passed" in out.stdout


def test_readme_imports_ideation_port_from_the_package():
    from quilt_port import IdeationPort

    assert IdeationPort.__name__ == "IdeationPort"


def test_projection_can_be_given_as_a_string():
    import asyncio

    from quilt_port import Port

    async def go():
        port = Port(user_id="casey", projection="python")
        async with port.session() as session:
            return await session.record({"step": 1})

    assert asyncio.run(go()).tier.value == "python"
