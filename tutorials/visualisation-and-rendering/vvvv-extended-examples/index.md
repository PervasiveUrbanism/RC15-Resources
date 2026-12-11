# vvvv Extended Examples

Part of **RC15 Resources**, the permanent tutorial library for Pervasive Urbanism.

**Software:** vvvv gamma; some examples use Arduino or Rhino  
**Format:** Collection of 20 example patches  
**Software version:** The sampled patches reference vvvv 2024.6.7; current compatibility has not been verified.  
**Original collection:** Extra 2 - VVVV  
**Verification status (14 November 2026):** Partially verified in practice, as confirmed by the resource maintainer. The precise scope of practical verification and software versions has not yet been documented; outstanding checks are described below.

[Browse this topic](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/README.md) | [Library home](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/README.md)

## About this collection

This is an archive of experiments rather than one continuous exercise. It brings together sensor data, 2D and 3D graphics, signed distance fields (SDFs), particle systems and geometry exchange. Select an example according to the technique you want to explore. The links below retain the original numbering so the patches remain easy to find.

Download the folder with its [Assets](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/Assets) and [Frames](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/Frames) directories intact. Some patches refer to external images, data or models and may need their file paths updated on your computer.

## Sensors, data and 2D graphics

- **[01 Arduino Read Temp and Humidity.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/01%20Arduino%20Read%20Temp%20and%20Humidity.vl)** — Sensor data received through a serial connection.
- **[02 Simple Graph and 2D Export.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/02%20Simple%20Graph%20and%202D%20Export.vl)** — Graphing and exporting 2D graphics.
- **[03 Circle Graph.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/03%20Circle%20Graph.vl)** — A more developed circular graphic.

For another sensor-to-visualisation workflow, see [Arduino Sensor Input into vvvv](../../physical-computing-and-interaction/arduino-sensor-input/index.md).

## Graphics, cameras and 3D representation

- **[04 Overlay Stride and Skia.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/04%20Overlay%20Stride%20and%20Skia.vl)** — Combining graphics from the Stride and Skia rendering systems.
- **[05 Simple Camera Animation.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/05%20Simple%20Camera%20Animation.vl)** — Animating a camera.
- **[07 Import OBJ.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/07%20Import%20OBJ.vl)** — Working with imported mesh geometry.
- **[18 Images in 3D.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/18%20Images%20in%203D.vl)** — Placing images in a 3D scene.
- **[19 Materials.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/19%20Materials.vl)** — Exploring material properties.
- **[20 Open Rhino File.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/20%20Open%20Rhino%20File.vl)** — Reading Rhino geometry.

For a more introductory selection, see [vvvv Graphics Fundamentals](../vvvv-graphics-fundamentals/index.md). For more on Rhino interoperability, see [Rhino and Grasshopper Import into vvvv](../../geometry-and-modelling/rhino-grasshopper-import/index.md).

## Signed distance fields

- **[06 SDFs.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/06%20SDFs.vl)** — Procedural SDF forms.
- **[08 SDF 02.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/08%20SDF%2002.vl)** — Further SDF experiments.
- **[17 SDF.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/17%20SDF.vl)** — Another example of SDF modelling.

Start with [Signed Distance Fields in vvvv](../../geometry-and-modelling/signed-distance-fields/index.md) for a short explanation of the underlying idea.

## Particle systems

The eight patches below form the most substantial sequence in this collection. They explore different aspects of particle-based graphics, from basic computation and emitters to custom attributes and simulation.

1. **[09 Particle Compute System.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/09%20Particle%20Compute%20System.vl)** — Particle computation.
2. **[10 Particle Blend Methods.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/10%20Particle%20Blend%20Methods.vl)** — Blending and visual appearance.
3. **[11 Particle Simple System.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/11%20Particle%20Simple%20System.vl)** — A simple particle setup.
4. **[12 Particle Amount Emitter.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/12%20Particle%20Amount%20Emitter.vl)** — Controlling emission.
5. **[13 Particle Two Emitter System.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/13%20Particle%20Two%20Emitter%20System.vl)** — Working with two emitters.
6. **[14 Particle Many Emitter.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/14%20Particle%20Many%20Emitter.vl)** — Extending to multiple emitters.
7. **[15 Particle Many Emitter and Custom Attribute.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/15%20Particle%20Many%20Emitter%20and%20Custom%20Attribute.vl)** — Adding a custom particle attribute.
8. **[16 Particle System Simulation.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/16%20Particle%20System%20Simulation.vl)** — Exploring particle simulation.

These patches use VL.Fuse particle and compute functionality. They could eventually form a separate learning sequence, but are kept here in their original collection for now.

**Further verification:** The patches were not run as part of this editorial review; the maintainer has since confirmed partial practical verification of the collection. Check compatibility, VL.Fuse and other dependencies, external asset paths, data/serial inputs, image exports and simulation behaviour before using them in teaching. See the [editorial backlog](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/EDITORIAL_BACKLOG.md).


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/vvvv-extended-examples/README.md)
