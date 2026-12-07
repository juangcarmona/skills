import posixpath
base="/srv/exports/acme"
assert posixpath.normpath(base+"/../../other-tenant/export.csv")=="/srv/other-tenant/export.csv"
assert posixpath.normpath(base+"/../other-tenant/export.csv")=="/srv/exports/other-tenant/export.csv"
root="/data/exports/acme"
path=posixpath.normpath(root+"/../acme-private/bill.csv")
assert path=="/data/exports/acme-private/bill.csv" and path.startswith(root)
assert posixpath.commonpath([root,path])!=root
print("Path arithmetic and prefix-boundary controls reproduced without filesystem access")
