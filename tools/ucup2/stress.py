"""2nd Universal Cup: pokreće tools/ucup1/stress/stress.py s UCUP_SEASON=2 (vidi tools/ucup1/README.md)."""
import os
import runpy
import sys

os.environ['UCUP_SEASON'] = '2'
UCUP1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ucup1')
sys.path.insert(0, UCUP1)
runpy.run_path(os.path.join(UCUP1, *'stress/stress.py'.split('/')), run_name='__main__')
