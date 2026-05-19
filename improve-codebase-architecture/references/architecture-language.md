# Architecture Language

Use these terms exactly in architecture suggestions.

## Terms

Module:
Anything with an interface and an implementation. A function, class, package, route group, feature slice, or subsystem can be a module.

Interface:
Everything a caller must know to use a module correctly: types, invariants, ordering constraints, error modes, required configuration, authorization expectations, performance characteristics, and lifecycle rules.

Implementation:
The code inside a module. The implementation may contain private helper modules or internal seams, but those should not leak into the module's public interface.

Depth:
Leverage at the interface. A deep module puts substantial behavior behind a small, coherent interface. A shallow module exposes nearly as much complexity as it hides.

Seam:
The place where an interface lives and behavior can be changed without editing every caller. Use "seam" when discussing where variation belongs.

Adapter:
A concrete implementation that satisfies an interface at a seam. Examples include an HTTP adapter, database adapter, filesystem adapter, in-memory adapter, or test adapter.

Leverage:
What callers get from depth: more useful behavior per interface concept they must learn.

Locality:
What maintainers get from depth: changes, bugs, knowledge, and verification concentrated in one place.

## Principles

- Depth is a property of the interface, not the number of implementation lines.
- The deletion test: if deleting a module removes complexity, it was probably pass-through; if the complexity reappears across callers, it was earning its keep.
- The interface is the test surface. Tests should prove behavior through the same seam callers use.
- One adapter is usually a hypothetical seam. Two adapters, often production plus test, make the seam real.
- Internal seams are allowed, but they should not become part of the external interface only for tests.

## Rejected Framings

- Do not equate interface with only a type signature.
- Do not treat file size as architecture quality.
- Do not use "clean architecture" as a conclusion. State the concrete depth, locality, or testability problem.
- Avoid generic terms such as component, service, layer, or boundary when module, interface, seam, or adapter is more precise.
