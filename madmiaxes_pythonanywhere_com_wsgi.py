import sys

path = '/home/madmiaxes/mysite'
if path not in sys.path:
    sys.path.insert(0, path)

from run import app as application