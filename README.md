# Random Facts CLI

A small, offline command-line fact browser for Linux. The project targets **Ubuntu 24.04.5 LTS (x86_64)** and builds a native Debian `.deb` package. It uses Python 3 and has no runtime network dependency.

## Install

Download the latest `.deb` from the repository's **Actions** tab (workflow artifact), then install it:

```bash
sudo apt install ./random-facts-cli_1.0.0_all.deb
```

After installation:

```bash
fact
fact animal
fact fast-food
fact space
fact science
fact history
fact technology
fact 9/11
fact categories
fact --help
```

## Commands

- `fact` — show a random fact from any standard category.
- `fact <category>` — show a random fact from one category.
- `fact 9/11` — run the dedicated custom command hook in `src/randomfacts/custom_commands.py`. This is intentionally a separate implementation point for the project's 9/11 educational facts.
- `fact categories` — list available categories and custom commands.
- `fact --count 5 animal` — show five facts from a category.
- `fact --version` — print the installed version.

Category names accept spaces, underscores, or hyphens (for example, `fast food`, `fast_food`, and `fast-food`). The 9/11 command also accepts `fact 911`.

## Implementing the custom command

Edit `nine_eleven()` in `src/randomfacts/custom_commands.py`. The CLI already routes `fact 9/11` and `fact 911` to that function, so the custom implementation does not need to change the argument parser.

## Build the Debian package locally

On Ubuntu 24.04:

```bash
git clone https://github.com/bentleyplayz59-creator/random-facts-cli.git
cd random-facts-cli
./scripts/build-deb.sh
```

The package is architecture-independent (`all`) and requires Python 3.12 or newer. The GitHub Actions workflow builds it on Ubuntu 24.04 and uploads the `.deb` as an artifact.

## Project scope

This is a Linux userspace command-line package, not a virtual machine or a separate operating system. Installing it does not modify the phone's Android OS. It is designed to run inside a compatible Ubuntu/Debian environment.

## License

MIT. See [LICENSE](LICENSE).
