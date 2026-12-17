# 1. Introduction — From Points to Landscapes

**Level:** Beginner  
**Software:** QGIS, Rhino/Grasshopper, Adobe Illustrator  
**Topic:** Mapping and spatial analysis

[Density Landscapes overview](index.md) · [Existing technical draft](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/mapping-and-spatial-analysis/sentiment-landscapes/TUTORIAL.md)

## Making sense of dense geographical data

How many photographs were taken along the Thames? At first, a dot for each photograph seems a good way to find out. Zoom out to see the whole city, though, and the dots begin to overlap. A hundred photographs taken from the same bridge can look like a single point.

![Blue and white points trace the Thames and clusters across London](Images/PSD%20Starfield.png)

*Where the dots merge into white, can you still tell how many records share a location?*

## From individual points to spatial patterns

A heatmap uses colour to show where points cluster. What happens if we use height instead?

![A city map, raised peaks and contour drawings shown together](Images/Landscape.png)

*Cartographies of Affect: Between Destinations, 2024/26*

Rather than displaying every observation individually, we divide our study area into a regular grid. Each grid cell collects information from the points falling within its boundaries. We can then calculate a value for each cell, such as the number of photographs or the average price of properties sold there.

These values become the elevations of a new landscape. Areas with higher values rise into peaks, while areas with lower values remain closer to the ground. By connecting these elevations into a continuous surface, we create a topography that expresses the geographical distribution of the data.

The resulting landscape is not a representation of the physical terrain. It is an **artificial topography constructed from information**.

## Our example: Photographing London

To explore this method, we will work with geolocated photographs from Flickr, an online photography platform. The London project provides an example of the result, not a fixed image or dataset that you need to reproduce.

Photographs uploaded to Flickr can contain geographical coordinates indicating where they were taken. By collecting these locations within a defined area of London, we can investigate how photographic activity is distributed across the city.

![A collection of photographs displayed on Flickr](Images/Flickr.png)

*For the map we need the location attached to each photograph, rather than the image itself.*

A peak marks a square with many recorded photographs. Could that be a landmark, or the bridge from which people photograph it?

The map cannot tell us which places are most popular or most appreciated. The distribution is influenced by who uses Flickr, what they choose to photograph and which photographs contain usable location information. Understanding these limitations is part of interpreting the landscape.

## What we will create

![Example landscape created using geographical photograph data](Images/ViewCapture20250712_174129.png)

*An example from the archived London project. Your own data, grid and height mapping will produce a different landscape.*

The tutorial follows a continuous workflow across three applications.

We begin in **QGIS**, where we collect geographical data, divide our study area into a grid and calculate the number of photographs in each cell.

We then move to **Rhino and Grasshopper**, using the Heron plugin to position the geographical data and translate the recorded counts into a three-dimensional surface.

Finally, we develop the visual representation using contour lines, geographical context and **Adobe Illustrator**. The aim is to create a graphic that is both expressive and analytically meaningful.

Although we use Flickr photographs for this exercise, the method is not specific to photography. The same process could be applied to property prices, population statistics, environmental measurements or other datasets containing geographical coordinates and numerical values.

[Continue to Chapter 2: Collecting Flickr Data in QGIS](02-collecting-flickr-data.md)


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/mapping-and-spatial-analysis/sentiment-landscapes/01-introduction.md)
