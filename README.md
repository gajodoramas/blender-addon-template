# Blender Add-on Template
![Python version badge](https://img.shields.io/badge/Python%203.13+-3776AB?logo=python&logoColor=FFD43B)
![Blender version badge](https://img.shields.io/badge/Blender%205.2+-3776AB?logo=blender&logoColor=F5792A)

Structured starting point for developing **Blender** add-ons.

## Set Up Instructions
This guide shows how to set up a custom scripts folder so you can reload your add-on with **Reload Scripts** without restarting **Blender**.

1. **Open preferences**:
    Open **Blender** preferences by pressing `Ctrl + ,` or going to `Edit → Preferences` in the **Blender** topbar menu.

    ![Set Up Instruction Image][blender_addon_01]

2. **Add custom scripts directory**:
    In the File Paths section, add a custom scripts directory.
    Make sure there is a directory named `addons` (lowercase) inside the selected folder and place the addon inside it.

    ![Set Up Instruction Image][blender_addon_02]

3. **Save preferences**:
    Save your preferences so the settings persist between **Blender** sessions.

4. **Refresh local add-ons**:
    Refresh local add-ons. Your add-on should now appear in the list for enabling/disabling.
    Refreshing only rescans the scripts folders and re-reads `bl_info`; it does not reload Python code. To apply code changes during development, use **Reload Scripts** instead (see [Reloading During Development](#reloading-during-development)).

    ![Set Up Instruction Image][blender_addon_03]

5. **Activate the addon**:
    Search for your add-on and activate it.
    
    ![Set Up Instruction Image][blender_addon_04]

## Reloading During Development
After editing `__init__.py` or any submodule (e.g. `controllers/operators.py`, `views/panels.py`), run **Reload Scripts** from the Scripting workspace (or search for it with `F3`) — no need to restart **Blender**.

**Reload Scripts** unregisters the add-on, reloads `__init__.py`, and calls `register()` again. Before registering, `register()` reloads every submodule of the package, dependencies first (for example `controllers/operators.py` before `views/panels.py`, which imports from it), so code changes take effect immediately.

> [!NOTE]
> **Refresh Local** is not enough to reload code changes: it only rescans the scripts folders and re-reads `bl_info` from `__init__.py`, without executing or reloading any code. Use it when you add or remove an add-on so **Blender** notices it, and use **Reload Scripts** to apply edits.

## Custom Scripts Directory Structure
Here’s an example of how your custom scripts directory might be organized when adding **Blender** add-ons.

> [!NOTE]
> **Blender** supports both single-file and folder-based add-ons.

```
custom scripts directory/
    └── addons/
        ├── addon.py              # Single-file add-on
        └── addon_folder/         # Folder-based add-on
            ├── __init__.py
            ├── other_module.py
            └── ...
```

[blender_addon_01]: https://res.cloudinary.com/vmfp1ov3/image/upload/v1786990972/blender_addon_01.webp
[blender_addon_02]: https://res.cloudinary.com/vmfp1ov3/image/upload/v1786990972/blender_addon_02.webp
[blender_addon_03]: https://res.cloudinary.com/vmfp1ov3/image/upload/v1786990972/blender_addon_03.webp
[blender_addon_04]: https://res.cloudinary.com/vmfp1ov3/image/upload/v1786990972/blender_addon_04.webp
