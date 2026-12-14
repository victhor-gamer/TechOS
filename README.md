# TechOS

**TechOS — O futuro que o passado imaginou, continua.**

TechOS is an experimental Debian-based Linux distribution project. The repository contains two editions: **TechOS Normal**, the full-featured Live ISO project, and **TechOS Mini**, a lightweight JWM-based edition for low-memory computers.

## Editions

### TechOS Normal

TechOS Normal is the main edition, focused on a customized Debian Live system with a complete desktop experience and TechOS branding.

- **Base:** Debian (Forky / Debian 14 development series)
- **Architecture:** AMD64 (x86_64)
- **Desktop:** Cinnamon (planned/configured for the main edition)
- **Image type:** Debian Live ISO with Debian Installer integration
- **Status:** TechOS 1.0 Unstable — experimental development and testing

The first AMD64 Live ISO was generated and has been undergoing QEMU boot and installer validation. Work on the main edition includes TechOS boot artwork, Plymouth animation, wallpaper and installer branding, and TechOS Welcome.

### TechOS Mini

TechOS Mini is the lightweight edition, designed to keep the base desktop usable on modest hardware.

- **Base:** Debian (Forky / Debian 14 development series)
- **Architecture:** AMD64 (64-bit)
- **Desktop:** JWM
- **Display manager:** LightDM
- **Installer:** Debian Installer (GTK)
- **Package management:** APT
- **Virtual machine testing:** QEMU/KVM

#### Memory requirements

These values reflect the current QEMU tests, not universal hardware guarantees.

| RAM | Status |
| ---: | --- |
| 285 MB | Lowest tested configuration that reached the desktop; experimental |
| 512 MB | Low-memory configuration; constrained |
| 1 GB | Recommended |
| 2 GB | Firefox multi-tab browsing tested smoothly |
| 4 GB | Additional memory headroom for multitasking |

The 285 MB result is a laboratory test of the base desktop, not a practical recommendation for everyday browsing. Applications such as Firefox need substantially more memory. Actual results depend on hardware, applications, and VM settings.

## Current project status

Both editions are experimental and may change.

- **TechOS Normal:** Live ISO generation and QEMU boot/installer validation are in progress. Hardware compatibility and installation need further testing.
- **TechOS Mini:** JWM and LightDM have been tested in QEMU at low memory settings. Firefox was launched and used for basic page-loading and multi-tab tests.

Neither edition should be considered a stable release.

## TechOS Welcome

The main edition includes the TechOS Welcome application. Run it on a Debian-based development system with Python 3 and Tkinter:

```sh
python3 apps/techos-welcome/src/techos_welcome.py
```

Build its Debian package (requires `dpkg-deb`):

```sh
sh scripts/build-deb.sh
```

## Building

For the main Live ISO, configure and build with:

```sh
./scripts/configure-iso.sh
sudo ./scripts/build-iso.sh
```

See the [Build Guide](docs/BUILD.md), [Development Guide](docs/DEVELOPMENT.md), and [Testing Guide](docs/TESTING.md) for current project instructions. Build steps and available targets may differ between editions.

## Documentation

- [About TechOS](docs/ABOUT.md)
- [Roadmap](docs/ROADMAP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Features](docs/FEATURES.md)
- [Package Management](docs/PACKAGES.md)
- [Build System](docs/BUILD.md)
- [Installation](docs/INSTALL.md)
- [Releases](docs/RELEASES.md)
- [Security Policy](docs/SECURITY.md)
- [Contributing](docs/CONTRIBUTING.md)

## Contributing

TechOS is an experimental project. Bug reports, test results, and suggestions are welcome. Read [CONTRIBUTING.md](docs/CONTRIBUTING.md) before opening a pull request.

## License

TechOS is licensed under the GNU General Public License v3.0. See [LICENSE](LICENSE).
