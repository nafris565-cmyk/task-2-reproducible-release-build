import tarfile, hashlib, os, subprocess, shutil, glob

def members(path):
    result = {}
    with tarfile.open(path, "r:gz") as tar:
        for m in tar.getmembers():
            if m.isfile():
                data = tar.extractfile(m).read()
                result[m.name] = (hashlib.sha256(data).hexdigest(), data)
    return result

u1 = glob.glob("evidence/**/upload-1/**/*.tar.gz", recursive=True) + glob.glob("evidence/upload-1/*.tar.gz")
u2 = glob.glob("evidence/**/upload-2/**/*.tar.gz", recursive=True) + glob.glob("evidence/upload-2/*.tar.gz")
print("upload-1 file:", u1)
print("upload-2 file:", u2)

a = members(u1[0])
b = members(u2[0])

print("\nDIFFERENT FILES:")
for name in sorted(set(a) | set(b)):
    ha = a.get(name, ("missing", b""))[0]
    hb = b.get(name, ("missing", b""))[0]
    if ha != hb:
        print(name)
        print(" upload-1:", ha)
        print(" upload-2:", hb)

prod_files = glob.glob("evidence/**/*.sha256", recursive=True)
print("\nPROD FILE:", prod_files)
prod = open(prod_files[0]).read()
print(prod)

print("\nBUILD TWICE:")
hashes = []
for i in [1, 2]:
    out = subprocess.check_output(["python", "build.py"], cwd="repo", text=True)
    print(out.strip())
    tar_path = glob.glob("repo/dist/*.tar.gz")[0]
    shutil.copy(tar_path, f"build-{i}.tar.gz")
    hashes.append(hashlib.sha256(open(tar_path, "rb").read()).hexdigest())
print("same fingerprint:", hashes[0] == hashes[1])

x = members("build-1.tar.gz")
y = members("build-2.tar.gz")
print("\nCHANGED BETWEEN BUILDS:")
for name in sorted(set(x) | set(y)):
    if x.get(name, ("", b""))[0] != y.get(name, ("", b""))[0]:
        print(name)
        print(" build-1:", x[name][1][:500])
        print(" build-2:", y[name][1][:500])