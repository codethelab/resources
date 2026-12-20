# Code the Lab: resources

Open data, configs, recipes and tools that go with the pieces on [codethelab.com](https://codethelab.com).

The site is for reading. This repo is for checking our work and reusing it. Every Bench piece links its raw data here, and every Tested Recipe links its script and CI run.

## What's here

| Folder | Contents |
|---|---|
| `bench/` | Raw benchmark data (CSV) plus the method used to collect it |
| `recipes/` | Runbooks as scripts, each with a README and the piece it belongs to |
| `configs/` | Configs copied from running systems, with secrets removed and versions pinned |
| `tools/` | Small scripts and calculators referenced in pieces |

Each item's README gives the piece it belongs to, its source label (Ran it, Researched or Opinion), the date it was last verified, and the hardware and software it was tested on.

## Status labels

- **CI-tested:** CI runs the script in a throwaway container whenever it changes.
- **Hand-tested:** we ran it by hand on the date shown.
- **Untested:** we haven't run it. Treat it as a starting point.

## Using this

Read a script before you run it, especially anything that touches disks, networks or firewalls. Nothing here is guaranteed to suit your setup. The README for each item says who it's not for.

## Contributing

Corrections and reruns are welcome. If you run one of our benchmarks and get a different number, open an issue or a PR adding your results file next to ours, with your hardware and versions. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

- Code (scripts, tools, recipes): [MIT](LICENSE)
- Data and written content (CSV files, READMEs): [CC BY 4.0](LICENSE-DATA)
