# Task 2: Reproducible Release Build

## Commands I ran

python investigate.py > result.txt
cd repo; python build.py; Start-Sleep -Seconds 2; python build.py; cd ..
Get-Content repo\build\staging\BUILD-INFO.json

My investigation script is investigate.py and its output is in result.txt. It compared every file inside the two kathavan-api-2.14.0.tar.gz uploads using SHA-256, and then compared those fingerprints with prod-api-01_release-2.14.0.sha256.

## Which upload is live

Upload 2 is live on prod-api-01. For example, BUILD-INFO.json has fingerprint 06c0233484db09a96a31999e8597e46c67a5065b43f7c5a85ee6d931e2373aae in both upload 2 and the prod file, src/kathavan_api/app.py has 88023cbf5cfe37fb9963a34dac44af6e97eaa88be301fa406f36b6117e0f8f29 in both, and src/kathavan_api/templates/series.html has 5ffae9d9a0e144a83cd12c54417506228e4ae647ab49a357430befa13adb7ffc in both. Upload 1 has different fingerprints for these files, and it also contains config/local-overrides.json, which is not in the prod list at all.

## Building twice

I ran python build.py twice in the repo folder. The two fingerprints were different, so the same source did not make the same release file.

## One cause I repaired

In build.py, the write_metadata function wrote the current time into BUILD-INFO.json. Every build got a new time, so BUILD-INFO.json changed every time. I changed that one line to a fixed value: "built_at": "2026-01-01T00:00:00+00:00". After the change, BUILD-INFO.json shows that fixed time, so this time difference is gone. The repaired file is build.py in this repository.

## Explanation

Upload 2 is the one running live, because its file fingerprints match the fingerprints taken from prod-api-01. Upload 1 cannot be live, because its fingerprints are different and it has an extra local overrides file that prod does not have. Two builds from the same source should be exactly the same, so anyone can rebuild a release and check it against the file on the server. If the fingerprint matches, we know the live file really came from that source. If every build is different, we can never prove that, and a changed or damaged file can hide among the normal differences. That is why things like the build time must not change the release file. Removing one changing cause at a time makes the build reproducible and easier to trust.
