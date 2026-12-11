# Changelog

HypoFuzz is now part of Hypothesis, and changes are recorded in the
[Hypothesis changelog](https://hypothesis.readthedocs.io/en/latest/changelog.html).
The changelog for earlier standalone releases is
[kept in the Hypothesis docs](https://hypothesis.readthedocs.io/en/latest/hypofuzz/changelog.html).

## 26.12.01

This is the final release of the `hypofuzz` package.  HypoFuzz was merged into
Hypothesis in version 6.171.0, so this release contains no code of its own: it
depends on `hypothesis[fuzz]`, and re-exports `in_hypofuzz_run` with a
deprecation warning.  Install `hypothesis[fuzz]` and import from
`hypothesis.extra.hypofuzz` instead.
