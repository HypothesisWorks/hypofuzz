# HypoFuzz is now part of Hypothesis

HypoFuzz, the adaptive fuzzer and dashboard for [Hypothesis](https://hypothesis.readthedocs.io)
tests, was merged into Hypothesis itself in version 6.171.0.  It is developed in
the [Hypothesis repository](https://github.com/HypothesisWorks/hypothesis), and
released under the same MPL-2.0 license.

```shell
pip install "hypothesis[fuzz]"
hypothesis fuzz
```

Read more in [the HypoFuzz section of the Hypothesis docs](https://hypothesis.readthedocs.io/en/latest/hypofuzz/index.html),
or [try the dashboard in your browser](https://hypothesis.works/demo/hypofuzz/).


## Migrating from the `hypofuzz` package

1. Install `hypothesis[fuzz]` (version 6.171.0 or later).
2. If you import `in_hypofuzz_run`, import it from `hypothesis.extra.hypofuzz`.
3. Uninstall `hypofuzz`.

The `hypothesis fuzz` command, the `"hypofuzz"` backend, and your existing
database of saved inputs keep working unchanged.

The final release of the `hypofuzz` package, from this repository, contains no
code of its own.  It depends on `hypothesis[fuzz]` and re-exports
`in_hypofuzz_run`, so that existing installations keep working while you migrate.
Earlier releases are ignored by current versions of Hypothesis if they are still
installed; their source is at [the `v25.11.01` tag](https://github.com/HypothesisWorks/hypofuzz/tree/v25.11.01).

Please report bugs and request features on
[the Hypothesis issue tracker](https://github.com/HypothesisWorks/hypothesis/issues).
