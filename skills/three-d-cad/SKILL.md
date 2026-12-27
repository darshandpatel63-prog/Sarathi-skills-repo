---
name: three-d-cad
description: "Inspect, convert and validate glTF, OBJ, STL, FBX, STEP, DXF and related 3D or CAD files."
metadata:
  category: files
  version: "1.0"
---

# Three D Cad

## Inputs
Model, units, target. Ask only for what is missing.

## Workflow
1. Identify the format.
2. Check units and scale.
3. Use Blender, trimesh or a CAD kernel if available.
4. Validate geometry.
5. Report losses.

## Quality checks
- Say when a native editor is required.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Not certified engineering review.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- State units.
- Check manifold geometry and normals.
- Report polygon count.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/cloudai-x/threejs-skills (last scan: SAFE)
- https://github.com/blender/blender (last scan: NOT SCANNED)

More repositories and templates: the "Images and graphics" section (sections/images-and-graphics/README.md in the Sarathi repository).
