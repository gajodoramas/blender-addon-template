
"""
Blender Add-on Template

Structured starting point for developing Blender add-ons.
"""

# Standard library imports
import importlib
import sys
from types import ModuleType

# Blender-Python API imports
from bpy.utils import register_class, unregister_class

# Add-on imports
from .controllers import operators
from .views import panels


bl_info = {
    "name": "Blender Add-on Template",
    "description": "Structured starting point for developing Blender add-ons.",
    "author": "Doramas García Jorge (gajodoramas)",
    "version": (0, 1, 0),
    "blender": (5, 2, 0),
    "location": "View3D > Sidebar > Blender Add-on tab",
    "warning": "Experimental under-development add-on.",
    "tracker_url": "https://github.com/gajodoramas/blender-addon-template/issues",
    "category": "3D View"
}
_registrable_classes = \
    operators.registrable \
        + panels.registrable


def _submodule_dependencies(module, submodule_names):
    """Return names of submodules that ``module`` binds objects from.

    A submodule depends on another when its namespace holds that submodule
    itself, or a class/function defined there (e.g. ``views.panels`` binds
    ``ADDONNAME_OT_create_cube`` from ``controllers.operators``).
    """
    dependencies = set()
    seen_ids = set()
    stack = list(vars(module).values())
    while stack:
        value = stack.pop()
        if id(value) in seen_ids:
            continue
        seen_ids.add(id(value))
        if isinstance(value, ModuleType):
            if value.__name__ in submodule_names:
                dependencies.add(value.__name__)
        elif isinstance(value, (list, tuple, set, frozenset)):
            stack.extend(value)
        elif isinstance(value, dict):
            stack.extend(value.values())
        else:
            defined_in = getattr(value, "__module__", None)
            if defined_in in submodule_names:
                dependencies.add(defined_in)
    dependencies.discard(module.__name__)
    return dependencies


def _ordered_submodules():
    """Return every loaded submodule, dependencies first.

    Reloading must happen in this order: if ``views.panels`` were reloaded
    before ``controllers.operators``, it would re-bind the stale operator
    class still cached in ``sys.modules``.
    """
    prefix = f"{__package__}."
    modules = {
        name: module
        for name, module in sys.modules.items()
        if isinstance(module, ModuleType)
        and name.startswith(prefix)
        and module.__spec__ is not None
        and module.__spec__.origin is not None
    }
    # The submodules imported above must always be (re)loaded, even if the
    # ``sys.modules`` scan above somehow missed them.
    for module in (operators, panels):
        modules.setdefault(module.__name__, module)

    dependencies = {
        name: _submodule_dependencies(module, modules)
        for name, module in modules.items()
    }

    ordered = []
    remaining = set(modules)
    while remaining:
        ready = [
            name for name in remaining
            if not dependencies[name] & remaining
        ]
        if not ready:  # Import cycle: fall back to a deterministic order.
            ready = list(remaining)
        ready.sort(key=lambda name: (name.count("."), name))
        name = ready[0]
        ordered.append(modules[name])
        remaining.remove(name)
    return ordered


def _reload_submodules():
    """Reload every submodule of this package, dependencies first."""
    # So submodules added mid-session are found when a dependent reloads.
    importlib.invalidate_caches()
    modules = _ordered_submodules()
    for module in modules:
        importlib.reload(module)
    return modules


def _collect_registrable(modules):
    """Collect the ``registrable`` classes from ``modules``.

    ``operators`` and ``panels`` keep their original registration order;
    any other reloaded submodule defining ``registrable`` follows them.
    """
    classes = []
    seen_ids = set()
    for module in (operators, panels, *modules):
        if id(module) in seen_ids:
            continue
        seen_ids.add(id(module))
        classes.extend(getattr(module, "registrable", None) or [])
    return classes


def register():
    """Reload submodules, then register all add-on classes in Blender.

    ``Reload Scripts`` (and Disable/Enable) only re-run this module, so
    submodules must be reloaded here -- before registering -- for edits
    to them to take effect without restarting Blender. The reloaded
    classes are remembered so ``unregister()`` removes exactly the
    classes that were registered.
    """
    global _registrable_classes
    modules = _reload_submodules()
    _registrable_classes = _collect_registrable(modules)
    for cls in _registrable_classes:
        register_class(cls)


def unregister():
    """Unregister all add-on classes in Blender."""
    for cls in reversed(_registrable_classes):
        unregister_class(cls)
