# Task 2: Reproducible Release Build

## Commands I ran

```powershell
python investigate.py > result.txt
cd repo; python build.py; Start-Sleep -Seconds 2; python build.py; cd ..
Get-Content repo\build\staging\BUILD-INFO.json
