# CrashScope

Group debugger reports by failure bucket or normalized exception and symbol. The example is a synthetic text fixture. For trusted local dumps install Debugging Tools for Windows, add cdb.exe to PATH and run `python crash.py first.dmp second.dmp`. Configure local symbols for your build. Keep dumps private. Review matching stacks before concluding a shared cause. Parse failures return exit code 1.

## Run locally

Use Python 3.12 in a virtual environment. Run from the repository root.

```powershell
python -m pip install -r requirements.txt
python -m unittest -v
python crash.py example.txt
```

The Windows workflow runs on pushes, pull requests and manual dispatch. Check the Actions log for results.
