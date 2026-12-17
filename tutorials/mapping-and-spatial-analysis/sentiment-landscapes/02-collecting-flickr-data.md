# 2. Collecting Flickr Data in QGIS

**Level:** Intermediate  
**Software:** QGIS, Flickr API (optional)  
**Topic:** Mapping and spatial analysis

[← Chapter 1: From Points to Landscapes](01-introduction.md) · [Density Landscapes overview](index.md)

We need a map of photograph locations, not the photographs themselves. You can use the London records supplied with this tutorial or collect your own from Flickr.

**You do not need a paid account to complete the exercise.** [Flickr requires a Pro subscription to request a new API key](https://www.flickrhelp.com/hc/en-us/articles/4404070036884-Flickr-API). If you don’t already have a working key or a Pro account, use the supplied data. Both routes lead to the same grid analysis.

## 2.1 Prepare a working folder

Create a folder called `Density-Landscapes` with a subfolder called `data`. Open a new project in QGIS and save it as `Density-Landscapes.qgz` in the main folder.

**To use the London data**, open [london_photos.csv](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/mapping-and-spatial-analysis/sentiment-landscapes/Qgis/london_photos.csv) on GitHub and choose **Download raw file**. Save it in `data` and go straight to [Chapter 3, section 3.1](03-spatial-density-qgis.md#31-start-with-the-photograph-point-layer). Skip the plugin and database setup.

**To collect your own points**, continue below. The [QGIS plugin listing](https://plugins.qgis.org/plugins/flickrdl/) identifies version 0.8 as experimental and intended for QGIS 3.x.

## 2.2 Install Flickr Metadata Downloader

QGIS supports additional tools called **plugins**. We will use the community-maintained [Flickr Metadata Downloader](https://plugins.qgis.org/plugins/flickrdl/), which searches Flickr for publicly available, geotagged photographs within a rectangular geographic boundary and stores metadata in a SpatiaLite database.

1. In QGIS, open **Plugins → Manage and Install Plugins…**.
2. Under **Settings**, enable the option to show **experimental plugins**. The current version of Flickr Metadata Downloader is listed as experimental.
3. Search for **Flickr Metadata Downloader** in the plugin manager.
4. Install and enable it. Look for its command under the **Web** menu, as described by the plugin author.

If it does not appear in the plugin manager, consult the [plugin's installation instructions](https://github.com/samanbey/flickrdl) and check whether your QGIS version is supported. The project's documentation also describes a manual installation route, but try the QGIS plugin manager first.

**Checkpoint:** you can find the Flickr Metadata Downloader command in QGIS. Do not proceed with a missing or disabled plugin.

## 2.3 Get a Flickr API key

An **Application Programming Interface (API)** allows one program to request information from another service. Here, the QGIS plugin sends a geographical search request to Flickr and receives information about matching photographs.

Flickr requires an **API key** to identify the application making requests. You do not need to write code to use this key with the plugin.

If you already have a working key for this use, continue to section 2.4. Otherwise, sign in to your Flickr Pro account and open the [API key application](https://www.flickr.com/services/api/misc.api_keys.html). Choose **Apply for Non-Commercial Key** for this non-commercial exercise. Explain which data you want and why. For example:

> I’m mapping the distribution of public, geotagged photographs in London for an urban design exercise. I’ll count the records in each 200-metre square and draw the results as a landscape.

Flickr reviews applications. If you are waiting for approval, use the London file in section 2.1. The downloader needs the key, not the secret. Keep both out of screenshots, shared files and GitHub.

## 2.4 Define the area of interest

Our **area of interest (AOI)** is the part of the city we want to investigate. Start with a manageable part of London rather than the whole city. A smaller area is useful for testing the connection and checking the resulting dataset.

The plugin defines its search using a **bounding box**: a rectangle described by its southern, northern, western and eastern boundaries. The values are geographic coordinates in decimal degrees.

- **West / east** refer to **longitude**.
- **South / north** refer to **latitude**.
- West must be smaller than east, and south smaller than north.

Find your study area in QGIS. In section 2.6 you can mark a rectangle directly on the map. If you record the bounds by hand, use longitude and latitude in decimal degrees, not projected coordinates in metres.

![QGIS map showing the London study area on either side of the Thames](Images/Grid.png)

*Use the bends of the Thames to locate the area. The grid shown here comes later, in Chapter 3.*

You can also read the four coordinates directly from [OpenStreetMap](https://www.openstreetmap.org/export). Zoom to your neighbourhood, select **Export**, then **Manually select a different area**. Drag the corners of the rectangle to adjust it. The numbers above and below the box in the sidebar are the northern and southern latitudes. The numbers to the left and right are the western and eastern longitudes. Keep any minus signs. There is no need to download the map.

![OpenStreetMap Export panel and a rectangular selection with adjustable corners](Images/OSM.png)

*The arrows show where to adjust the rectangle and read its limits. Map © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).*

## 2.5 Create an empty SpatiaLite database

Flickr Metadata Downloader stores its results in **SpatiaLite**, a spatial extension of the SQLite database format. A database can contain tables of records and geographic geometries in one file. QGIS can open these directly as map layers.

The plugin expects a SpatiaLite database to exist **before** starting the download. Simply creating an empty text file with the extension `.sqlite` will not initialise the required spatial database.

1. In QGIS, open the **Browser** panel. If it is hidden, enable it through **View → Panels → Browser**.
2. Find the **SpatiaLite** entry in the Browser.
3. Right-click and select **Create Database**.
4. Save a new database as `data/flickr_photos.sqlite` inside your working folder.
5. If necessary, right-click **SpatiaLite** again and use **New Connection** to register the database with QGIS.

You should now see the database in the Browser, even though it does not contain any downloaded photographs yet. You **do not need to create the Flickr photograph table manually**; the plugin creates its result table when it runs.

The database creation procedure is documented in the [QGIS SpatiaLite training manual](https://docs.qgis.org/3.44/en/docs/training_manual/databases/spatialite.html).

## 2.6 Download the photograph locations

Now open **Web → Flickr Metadata Downloader**. The plugin author's published workflow is:

1. Select the SpatiaLite database you created: `data/flickr_photos.sqlite`.
2. Enter your Flickr API key.
3. Enter a name for the results table if prompted, for example `flickr_london`.
4. Enter the bounding coordinates of your area of interest, paying attention to latitude versus longitude.
5. Press **Start** to download the public photograph metadata.

![Flickr Metadata Downloader with fields for the database, table and four bounds](Images/FlickrDownloader.png)

*The example coordinates are outside London. Replace all four values with your own bounds, or use Mark on canvas to select the area in QGIS.*

The plugin writes a new SpatiaLite table containing geographic point locations and attributes. According to its documentation, these include coordinates, user IDs, dates, tags and a small-thumbnail URL. The precise fields available can depend on the plugin version and returned records.

Allow the request to complete. For a first attempt, use a small area and check whether the table is created before trying a much larger search. API availability, service limits and how complete the returned records are may affect the result.

## 2.7 Explore what you collected

Add the new photo layer to the QGIS map if it has not been added automatically. Zoom to its extent and open its **Attribute Table**.

![QGIS attribute table with a separate row for each photograph](Images/FlickrDatabase.png)

*Compare two rows. Can you find photographs taken at the same location on different dates?*

Look at how the data is organised. **Each row represents a photograph record**, with attributes describing that photograph and a geographic location that QGIS can display as a point.

Check the following:

- Does the layer contain records, and are points displayed in the expected geographical area?
- How many records were returned? Note the feature count; this will be important for our later grid analysis.
- Which attributes are available? Look for photo identifiers, dates, user information and geographic coordinates.
- Are some points on top of one another? Zoom in to see why a dense point map may conceal the number of observations.

Save the QGIS project after checking the layer. Record your download date, area of interest and feature count in your working notes, because the results of an online query may change over time.

![An archived view of photograph locations in QGIS](Images/Screenshot%202025-07-12%20173724.png)

*Example from the supplied archive. Your own dataset, number of points and map appearance will differ.*

[Continue to Chapter 3: Analysing Spatial Density in QGIS](03-spatial-density-qgis.md)


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/mapping-and-spatial-analysis/sentiment-landscapes/02-collecting-flickr-data.md)
