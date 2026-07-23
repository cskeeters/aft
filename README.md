`aft` is a CLI tool used to extract values from fields in PDF forms (AcroForm).

# Example

```sh
aft employee.pdf | jq
```

```
FIELD NAME                          | VALUE
------------------------------------------------------------
employee_signature                  | /Sig
first                               | Chad
last                                | Skeeters
citizen                             | /Yes
employment_type                     | /full-time
hobbies                             | Pickleball
```

# Installation

`aft` is written in python because pypdf is so good.  It is designed to be installed and run as a `uv` tool.  You don't need admin privileges.

```sh
brew install python uv
```

```sh
git clone git@github.com:cskeeters/aft.git
cd aft
uv tool install .
```

# Related Tools

* [tyaf](https://github.com/cskeeters/tyaf)
* [afj](https://github.com/cskeeters/afj)
