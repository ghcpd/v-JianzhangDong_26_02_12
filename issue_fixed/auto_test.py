import importlib.util
import os
import sys
import traceback
import asyncio
from types import ModuleType

ROOT = os.path.dirname(__file__)
TEST_DIR = os.path.join(ROOT, 'tests')
LOG_DIR = os.path.join(ROOT, 'logs')
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, 'test_run.log')

results = []

def import_test_module(path):
    name = os.path.splitext(os.path.basename(path))[0]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

async def run_test_func(func):
    if asyncio.iscoroutinefunction(func):
        await func()
    else:
        func()

def run_all_tests():
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        f.write('Test run started\n')
        for fname in sorted(os.listdir(TEST_DIR)):
            if not fname.endswith('.py'):
                continue
            path = os.path.join(TEST_DIR, fname)
            f.write(f'Running {fname}...\n')
            try:
                mod = import_test_module(path)
            except Exception as e:
                f.write('FAILED to import module:\n')
                f.write(traceback.format_exc())
                results.append((fname, 'import-fail', str(e)))
                continue
            # find test functions
            for attr in dir(mod):
                if attr.startswith('test_'):
                    func = getattr(mod, attr)
                    try:
                        if asyncio.iscoroutinefunction(func):
                            asyncio.run(func())
                        else:
                            func()
                        f.write(f'  {attr}: PASS\n')
                        results.append((fname + '::' + attr, 'PASS', ''))
                    except AssertionError as ae:
                        f.write(f'  {attr}: FAIL (AssertionError)\n')
                        f.write(traceback.format_exc())
                        results.append((fname + '::' + attr, 'FAIL', str(ae)))
                    except Exception as e:
                        f.write(f'  {attr}: ERROR\n')
                        f.write(traceback.format_exc())
                        results.append((fname + '::' + attr, 'ERROR', str(e)))
        # summary
        passed = sum(1 for r in results if r[1]=='PASS')
        failed = sum(1 for r in results if r[1] != 'PASS')
        f.write(f'\nSummary: {passed} passed, {failed} failed/errored\n')
    return results

if __name__ == '__main__':
    run_all_tests()
    print('Done. See', LOG_FILE)
