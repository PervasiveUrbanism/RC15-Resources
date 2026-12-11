# Circular Graphs and 2D Export in vvvv

Part of **RC15 Resources**, the permanent tutorial library for Pervasive Urbanism.

**Software:** vvvv gamma (Skia)  
**Format:** Example patch, supplied data and PDF guide  
**Software version:** The patch references vvvv 2024.6; compatibility with newer releases has not been verified.  
**Original collection:** 240229_Circular Graph and 2d Export  
**Verification status (14 November 2026):** Partially verified in practice, as confirmed by the resource maintainer. The precise scope of practical verification and software versions has not yet been documented; outstanding checks are described below.

[Browse this topic](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/README.md) | [Library home](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/README.md)

## About this example

Circular graphs can turn numerical data into a spatial composition. Values might determine the location, size or appearance of marks arranged around a centre. This can create a visually engaging representation, but the design of the graph also affects how easily its data can be understood.

This vvvv example uses **Skia** for 2D graphics. The patch contains sections for circular layouts, graph construction and styling, including gradients, averages and glow effects. It also includes nodes for **PDF and image export** so the output can be developed further in a graphic-design application such as Illustrator or InDesign.

## Explore the example

Start with the [existing PDF guide](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/circular-graphs/Export.pdf), then open [240229_Circular Graph and 2d Export.vl](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/circular-graphs/240229_Circular%20Graph%20and%202d%20Export.vl) in vvvv. Keep the [supplied text data](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/circular-graphs/211215_004RC16M_shp.txt) in the same folder and check any local file paths within the patch.

Follow the data from the file-reading nodes through the circular graph layout and graphic styling. Experiment with one parameter at a time: for example, compare the legibility of an uncluttered graph with a version using stronger effects. Ask what each visual feature communicates about the underlying values.

Finally, inspect the patch's **PDFWriter**, **ImageWriter** and off-screen rendering components. Set a suitable output path, test an export and compare the resulting PDF and image. The export controls and output formats need verification in vvvv; do not assume that every effect will reproduce identically across formats.

The folder also includes an [example image](Image.png) to examine alongside your own result.

**Further verification:** The PDF guide has not yet been reviewed in full, and the example was not run in vvvv during that editorial pass. The maintainer subsequently confirmed partial practical verification. Check data paths, Skia rendering, the graph's interpretation and PDF/image export in a current installation. See the [editorial backlog](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/EDITORIAL_BACKLOG.md).


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/visualisation-and-rendering/circular-graphs/README.md)
