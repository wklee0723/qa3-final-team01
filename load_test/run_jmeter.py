import subprocess
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).parent
JMETER_BIN = Path(r"C:\Workspace\apache-jmeter-5.6.3\bin\jmeter.bat")

DASHBOARD_DIR = BASE_DIR / "dashboard"
RESULTS_DIR = BASE_DIR / "results"
JMX_FILE = BASE_DIR / "scripts" / "load_test_scenario_v1.jmx"
RESULT_JTL = RESULTS_DIR / "result.jtl"
JMETER_LOG = RESULTS_DIR / "jmeter.log"

# clean
shutil.rmtree(DASHBOARD_DIR, ignore_errors=True)
shutil.rmtree(RESULTS_DIR, ignore_errors=True)
DASHBOARD_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

cmd = [
    str(JMETER_BIN),
    "-n",
    "-t", str(JMX_FILE),
    "-l", str(RESULT_JTL),
    "-j", str(JMETER_LOG),
    "-e",
    "-o", str(DASHBOARD_DIR)
]

print("▶ Running JMeter...")
subprocess.run(cmd, check=True)
print("✅ JMeter finished")
