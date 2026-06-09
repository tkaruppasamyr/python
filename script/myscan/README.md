# Project Layout

mypkg/
├── mypkg/                   # Python package (importable)
│   ├── __init__.py
│   ├── cli.py               # entry point logic
│   └── core.py
├── tests/
│   └── test_cli.py
├── debian/                  # THE DEBIAN MACHINERY
│   ├── changelog            # required — version history
│   ├── compat               # debhelper compat level
│   ├── control              # package metadata + deps
│   ├── copyright            # DEP-5 machine-readable
│   ├── rules                # Makefile-style build script
│   ├── source/
│   │   └── format           # "3.0 (quilt)" or "(native)"
│   ├── mypkg.install        # file placement overrides
│   ├── mypkg.manpages       # optional man page list
│   └── mypkg.postinst       # optional maintainer script
├── man/
│   └── mypkg.1              # troff man page
├── pyproject.toml           # or setup.py + setup.cfg
└── README.md



### create Log file 

1. initial create file 

```bash

export DEBEMAIL="karuppasamy@zybricadmin.com"
export DEBFULLNAME="zybricadmin"

dch --create -v 1.0.0-1 --package myscan "Initial Debian packaging"

# increment and add entry
dch -i "Add --verbose flag to CLI"
dch -r ""                            # mark release (sets UNRELEASED → unstable)
```

### 1. Build 

1. Inside your project root:

```bash
dpkg-buildpackage -us -uc -b   # build without signing (-b = binary only)

``` 

2. Outputs appear in the PARENT directory:

```bash

ls ../mypkg_1.0.0-1_all.deb
ls ../mypkg_1.0.0-1_amd64.changes

```

3. Lint it — zero warnings is the standard:

```bash

lintian --pedantic ../mypkg_1.0.0-1_all.deb

```


# 2. Install and test

```bash

sudo dpkg -i ../mypkg_1.0.0-1_all.deb
mypkg --version
mypkg process /tmp/somefile
man mypkg

```