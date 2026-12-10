import runpy, traceback, sys, os
try:
    runpy.run_path(os.path.join(os.getcwd(), "research/quinn/cr_scratch/step12.6.4_c3/check_c3.py"), run_name="__main__")
except BaseException:
    print("C3_TRACEBACK", traceback.format_exc(), flush=True)
