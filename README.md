# TechOS Mini

**TechOS — O futuro que o passado imaginou, continua.**

TechOS Mini is an experimental, lightweight, Debian-based Linux distribution for AMD64 (x86_64) computers. It is designed to keep the desktop simple and responsive on low-memory hardware.

## TechOS Mini at a glance

- **Base:** Debian (Forky / Debian 14 development series)
- **Architecture:** AMD64 (64-bit)
- **Desktop environment:** JWM
- **Display manager:** LightDM
- **Installer:** Debian Installer (GTK)
- **Package management:** APT
- **Virtual machine testing:** QEMU/KVM

## Memory requirements

These values reflect the current QEMU tests, not universal hardware guarantees.

| RAM | Status |
| ---: | --- |
| 285 MB | Lowest tested configuration that reached the desktop; experimental |
| 512 MB | Desktop and Firefox startup tested; constrained |
| 1 GB | Recommended |
| 2 GB | Comfortable browsing test; Firefox opened multiple tabs smoothly |
| 4 GB | Additional memory headroom for multitasking |

The 285 MB result is a laboratory test, not a practical recommendation for everyday browsing. Applications such as Firefox need substantially more memory than the base JWM desktop.

## Current status

**TechOS Mini 1.0 Unstable — experimental development build.**

The system has been booted and installed in QEMU. The JWM desktop and LightDM login have been tested, including low-memory configurations. Firefox was also launched and used for basic page-loading and multi-tab tests.

Installation, hardware compatibility, networking, package selection, and performance still require broader testing on real computers. Results may vary depending on the virtual machine configuration and hardware.

## Project goals

- Keep the base system lightweight.
- Provide a usable 64-bit Debian-based desktop on modest hardware.
- Maintain a simple JWM interface.
- Develop TechOS-branded applications and system tools.
- Build a recognizable TechOS visual identity.

## Building

Build instructions and scripts are maintained in the repository. Start with:

- [Build Guide](docs/BUILD.md)
- [Development Guide](docs/DEVELOPMENT.md)
- [Testing Guide](docs/TESTING.md)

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
