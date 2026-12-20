# Contributing

Thanks for checking our work.

## Reruns and results

1. Run the benchmark or recipe as described in its README.
2. Add your results as a new file next to ours, for example `bench/<item>/results/<your-handle>-<date>.csv`. Don't edit our file.
3. In the PR description, list your hardware, OS, kernel, driver and software versions, and anything you changed from our method.

## Corrections

If something is wrong, open an issue with what you saw, what you expected, and your versions. We fix mistakes in place and log the change, with credit unless you'd rather not have it.

## New items

Open an issue first. Every new item needs a README with:

- the piece it belongs to (or "standalone")
- its source label: Ran it, Researched or Opinion
- its last-verified date
- the hardware and software it was tested on
- its status: CI-tested, Hand-tested or Untested
- who it's not for

## Rules

- Never commit secrets: no tokens, passwords, private keys, internal hostnames or public IPs. CI scans every PR.
- Pin versions wherever you can.
- Keep scripts readable. A comment explaining why something is done beats a clever one-liner.
