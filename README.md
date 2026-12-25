# Task 2: Reproducible Release Build

## Commands I ran

```powershell
python investigate.py > result.txt
cd repo; python build.py; Start-Sleep -Seconds 2; python build.py; cd ..
Get-Content repo\build\staging\BUILD-INFO.json
My investigation script is `investigate.py` and its output is in `result.txt`. It compared every file inside the two `kathavan-api-2.14.0.tar.gz` uploads using SHA-256, and then compared those fingerprints with `prod-api-01_release-2.14.0.sha256`.

## Which upload is live

Upload 2 is live on prod-api-01. For example, `BUILD-INFO.json` has fingerprint `06c0233484db09a96a31999e8597e46c67a5065b43f7c5a85ee6d931e2373aae` in both upload 2 and the prod file, `src/kathavan_api/app.py` has `88023cbf5cfe37fb9963a34dac44af6e97eaa88be301fa406f36b6117e0f8f29` in both, and `src/kathavan_api/templates/series.html` has `5ffae9d9a0e144a83cd12c54417506228e4ae647ab49a357430befa13adb7ffc` in both. Upload 1 has different fingerprints for these files, and it also contains `config/local-overrides.json`, which is not in the prod list at all.

## Building twice

I ran `python build.py` twice in the `repo` folder. The two fingerprints were different, so the same source did not make the same release file.
