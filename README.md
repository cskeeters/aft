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

```sh
brew install python uv
```

```sh
git clone git@github.com:cskeeters/aft.git
cd tyaf
# Requries uv to install the tool
make
```

# Related Tools

* [tyaf](https://github.com/cskeeters/tyaf)
* [afj](https://github.com/cskeeters/afj)
