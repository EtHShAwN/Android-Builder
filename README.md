# Android Builder

A lightweight, standalone, and transparent way to build Android apps and modules without relying on Gradle or Maven.

Android Builder is an experimental project that explores an alternative approach to Android build systems. Its goal is to reduce unnecessary build-system overhead and provide a more lightweight and independent build workflow.

This project is still in its early stages.

## Motivation

Building Android applications and modules often involves large build systems such as Gradle and dependency management tools such as Maven.

While these tools are powerful and widely used, they can introduce considerable overhead, especially for small projects or simple build tasks.

Android Builder aims to explore a different approach:

- Avoid relying on Gradle or Maven as build-system infrastructure.
- Keep the build process lightweight and transparent.
- Provide explicit control over build configuration and execution.
- Support a modular and extensible compilation pipeline.
- Make Android build workflows easier to understand and customize.

The goal is not to replace every existing Android build system, but to explore a simpler alternative for developers who value lightweight and independent tooling.

## Current Status

Android Builder is currently under development.

### Implemented

- [x] Application startup and initialization.
- [x] Command-line argument parsing.
- [x] Declarative, registration-based command-line parameter definitions.
- [x] Configuration file loading.

### Planned

- [ ] **Configuration Resolution**
  - Merge command-line arguments with configuration file values.
  - Resolve the final build configuration.

- [ ] **Build Orchestration (`orchestrator`)**
  - Execute build steps according to the resolved configuration.

- [ ] **Compilation Pipeline**
  - Support Java compilation through `javac`.
  - Implement dependency resolution and downloading through a custom Maven alternative.
  - Handle compilation inputs and outputs.
  - Generate build artifacts.

- [ ] **Android Build Support**
  - Integrate the necessary Android compilation tools.
  - Support Android-specific resource processing.
  - Generate DEX files.
  - Package Android applications into APK files.

**Note:** Android Builder cannot currently compile or package Android applications. The implemented functionality is currently limited to command-line argument parsing and configuration file loading.

## Architecture

The planned architecture consists of several major components:

```text
Application
    |
    v
CLI Configuration
    |
    v
Configuration File
    |
    v
Configuration Resolver
    |
    v
Orchestrator
    |
    v
Compilation Pipeline
    |
    +---- Java Compiler (javac)
    |
    +---- Dependency Resolver
    |
    +---- Android Build Tools
    |
    v
Build Artifacts
````

### Core Components

| Component            | Responsibility                             |
| -------------------- | ------------------------------------------ |
| CLI                  | Register and parse command-line arguments  |
| Conf | Load and merge configuration files             |
| Orchestrator         | Coordinate and execute build tasks         |
| Utils    |  useful utilities  |
| Compilation Pipeline | Handle compilation and artifact generation |

The architecture is subject to change as development progresses.

### Design Principles

* Lightweight: Minimize unnecessary dependencies and build-system overhead.

* Transparent: Keep build steps explicit and understandable.

* Modular: Separate configuration, orchestration, dependency resolution, and compilation.

* Independent: Avoid depending on Gradle or Maven to orchestrate the build process.

Android Builder may still use essential Android SDK tools, Java compilers, and other necessary development utilities. Independence from Gradle and Maven does not mean reimplementing every compiler or Android development tool.

### Contributing

Contributions, ideas, discussions, and suggestions are welcome.

Android Builder is still an experimental project, so there are plenty of opportunities to discuss its architecture and help shape its direction.

You do not need to submit code to participate. Discussing design decisions, proposing improvements, reporting issues, or experimenting with new features are all valuable contributions.

If you are interested in lightweight build systems, Android development, compilers, or dependency management, feel free to get involved.

### License

This project is licensed under the MIT License. See LICENSE for details.

### Disclaimer

Android Builder is an experimental project under development. Features and architecture may change significantly as the project evolves.
