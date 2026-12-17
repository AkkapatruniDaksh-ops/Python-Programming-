import os
import platform
import getpass
import sys

print("SYSTEM INFORMATION")
print("-------------------------")

print("Operating System:", platform.system())
print("OS Release:", platform.release())
print("Architecture:", platform.architecture()[0])
print("Machine:", platform.machine())
print("Hostname:", platform.node())
print("Username:", getpass.getuser())
print("Python Version:", sys.version)
print("Current Working Directory:", os.getcwd())