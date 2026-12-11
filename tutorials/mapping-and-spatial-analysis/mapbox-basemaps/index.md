# A better background map: Mapbox and QGIS

[RC15 Resources](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/README.md) · [Mapping and spatial analysis](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/mapping-and-spatial-analysis/README.md)

When preparing a map in QGIS, you often need a good-looking background quickly. OpenStreetMap is very useful while working, but its default colours, labels and level of detail are not always suitable for a presentation. Online mapping services offer an alternative: ready-made maps that you can customise without styling every street, building and park yourself.

[Mapbox](https://www.mapbox.com/) is one such service. Its map styles can be customised and brought into QGIS as backgrounds for your own drawings. Mapbox has a free usage allowance that may be sufficient for small teaching exercises, although limits, billing requirements and charges should be checked against the [current pricing](https://www.mapbox.com/pricing/).

We'll first bring a Mapbox map into QGIS. Once it is working, we'll use ChatGPT and Mapbox DevKit to adjust the style's appearance and compare the result with the original.

**Verification status (14 November 2026):** Workflow verified in practice, as confirmed by the resource maintainer. This records practical use rather than a new independent test; exact software versions have not yet been documented.

**You need:** QGIS, a [Mapbox account](https://www.mapbox.com/), and an internet connection. The second part uses ChatGPT with access to the **Mapbox DevKit** plugin. Mapbox services have usage limits and may incur charges.

## 1. Bring a Mapbox map into QGIS

![Mapbox website](LandingpageMapbox.png)

Start in [Mapbox Studio](https://console.mapbox.com/studio/), where you can explore ready-made map styles. A *style* defines the appearance of a map: the colours of roads and water, which labels are visible and how much detail appears at different scales. Choose a style that would make a useful background for one of your QGIS projects.

From your Mapbox account, open **Styles** and create a new style or duplicate one you like. Give it a recognisable name so you can find it later. Mapbox Studio lets you adjust the design manually, but for now we only need a working style to bring into QGIS.

![Mapbox account page](Mapbox%20-%20Personal%20Page.png)

![Creating a new Mapbox style](Mapbox%20-%20Create%20New%20Style.png)

![Customising a style in Mapbox Studio](Mapbox%20-%20Customise%20New%20Style.png)

### Find your style and access token

Open the style in Mapbox Studio and locate its **Style URL**. It will look like this:

```text
mapbox://styles/YOUR_USERNAME/YOUR_STYLE_ID
```

We need the username and style ID from this address. We also need a **public access token** from the [Mapbox Access Tokens page](https://console.mapbox.com/account/access-tokens/). Tokens allow applications such as QGIS to request maps from your Mapbox account. Use a token with suitable read permissions; do not use a secret write token.

![Locating the Mapbox style ID and access token](Mapbox%20-%20Style%20ID%20%26%20Token.png)

Use your **own** style ID and token, even if the screenshot shows a particular account. Access tokens should not be copied from someone else's image or committed to the repository.

QGIS cannot use the `mapbox://` address directly as a WMTS connection. Instead, substitute your username, style ID and token into this address:

```text
https://api.mapbox.com/styles/v1/YOUR_USERNAME/YOUR_STYLE_ID/wmts?access_token=YOUR_PUBLIC_ACCESS_TOKEN
```

This URL gives QGIS access to the map through **WMTS** (Web Map Tile Service). In simple terms, Mapbox renders the background and sends it to QGIS as a series of map tiles. We can display those tiles beneath our own spatial data, but they are not editable road or building geometries inside QGIS.

### Connect QGIS

In QGIS, open **Layer → Add Layer → Add WMS/WMTS Layer**. Select **New**, name the connection `Mapbox background`, and paste the URL above. Save the connection, click **Connect**, select the available layer and choose **Add**.

![Creating a Mapbox WMS/WMTS connection in QGIS](Qgis%20-%20New%20Connection.png)

![Editing the Mapbox connection in QGIS](Qgis%20-%20Edit%20Connection.png)

Move the new layer to the bottom of the **Layers** panel, beneath your own data. Navigate to an area you know and zoom in and out. Notice how roads, labels and buildings change as you move between scales.

**You now have a Mapbox basemap inside QGIS.** The background is being supplied by Mapbox; your analytical layers remain in QGIS. Save your QGIS project.

![Mapbox basemap displayed in QGIS](Qgis%20-%20Basemap%2001.png)

## 2. What if the background is too dominant?

Look at the map with your own data switched on. Are major roads drawing too much attention? Do place labels obscure your information? Are the land and water colours suitable for the graphic you want to make?

You could return to Mapbox Studio and adjust the style manually. Its interface is intuitive, and it has been a useful way to customise maps for years. But getting the colours, line weights and detail levels right can still take considerable time, particularly when you need to check the result at different zoom levels.

A newer possibility is to work on the Mapbox style through an AI assistant such as ChatGPT or Claude. Rather than hunting through settings, you can describe the changes you want, inspect the result and experiment with alternatives. Here we'll use **ChatGPT with Mapbox DevKit MCP**.

**MCP**, or *Model Context Protocol*, lets an AI assistant use tools provided by another application. Mapbox DevKit exposes tools for inspecting, creating and editing styles. It does **not** edit your QGIS layers or control QGIS itself. We change the map's appearance in Mapbox, then inspect that change in QGIS.

### Connect Mapbox DevKit

![Mapbox DevKit in ChatGPT](ChatGPT%20-%20MCP.png)

Mapbox provides a [hosted DevKit MCP server](https://docs.mapbox.com/location-ai/mcp-servers/devkit-mcp-server/), so there is no separate software to install on your computer.

In ChatGPT, open the **Plugins** area and look for the option to add a custom MCP server. If your account or workspace supports custom connections, use:

```text
https://mcp-devkit.mapbox.com/mcp
```

Name the connection **Mapbox DevKit** and follow the Mapbox **OAuth** sign-in. This grants the connection access to the Mapbox account you authorise. The precise ChatGPT menus may change; use the [official Mapbox setup guide](https://docs.mapbox.com/location-ai/mcp-servers/devkit-mcp-server/) if they differ from those shown here.

Once connected, begin with a simple request:

> List the Mapbox styles in my account. Identify the style I used in QGIS, and tell me whether it can be edited. Do not change anything yet.

This first request is important. It establishes which Mapbox account, style and version we're working with before we make changes.

### Make a lighter version

Rather than altering your original style, ask ChatGPT to **create an editable copy**. Then try a request like this:

> Create a lighter version of this basemap for an urban analysis drawing. Use a warm off-white land colour, pale blue water and restrained grey roads. Keep the labels readable but less prominent. Show me a preview before making further changes.

The assistant can inspect the style's layers and use DevKit to propose or apply changes. Review the preview critically. A colour that looks good at city scale can become muddy or overly prominent at street scale, because map styles can use different rules for different **zoom levels**.

Compare the result at three scales: a broad neighbourhood view, a street-level view and a close detail. If the background becomes darker or busier as you zoom, ask the assistant to inspect the relevant layers and zoom-dependent colour or visibility rules. Be specific about what you want to preserve, and check which style was actually changed.

Compare your edited map with the original at the same location and zoom level. A future screenshot can illustrate this comparison once the revised style has been checked in QGIS.

## 3. Return to QGIS

Once you are satisfied with the edited style, make sure you are using its **published** version. Copy the username and style ID of the new style and create another WMS/WMTS connection in QGIS using the same URL pattern as before. If you edited an existing published style instead, refresh or reconnect its layer.

Keep both basemaps in the project. Toggle between them while leaving your own data visible. Which background makes the analysis easier to read? What happens when you zoom in? The point is not simply to produce a prettier map, but to recognise that the background influences what the viewer notices.

**The exercise ends here:** one map in QGIS, two alternative backgrounds, and a decision about which better supports your information.

## If something doesn't work

| Problem | First thing to check |
| --- | --- |
| QGIS cannot connect | Confirm the WMTS URL, style ID and public token. Check that the token can access the style. |
| The background is blank | Check layer visibility, map location and whether the Mapbox style has been published. |
| ChatGPT cannot see your styles | Confirm that Mapbox DevKit is connected and authorised for the intended Mapbox account. |
| The edited map doesn't appear in QGIS | Check whether ChatGPT edited a copy, a draft or the published style. A copy has a different style ID; cached map tiles may also delay updates. |
| The colour changes unexpectedly as you zoom | Ask DevKit to inspect the relevant style layers, expressions and zoom-dependent rules; compare several scales. |

Two details are worth remembering. **QGIS receives raster map tiles**, not the editable Mapbox style. And Mapbox Studio can have a **draft** that differs from the published style delivered to QGIS; changes made through the Styles API may affect the published version without changing Studio's draft. Always check which version you're viewing. <https://docs.mapbox.com/api/maps/styles/#drafts>

Before distributing a final map, retain the required Mapbox and data-source attribution. Avoid publishing your personal access token in shared project files or screenshots.

---

**Further reference:** [Mapbox: using a map in ArcGIS and QGIS](https://docs.mapbox.com/help/ja/tutorials/mapbox-arcgis-qgis/?step=3) · [Mapbox Styles API and WMTS endpoint](https://docs.mapbox.com/api/maps/styles/#retrieve-a-maps-wmts-document) · [Mapbox DevKit MCP](https://docs.mapbox.com/location-ai/mcp-servers/devkit-mcp-server/)

**Editorial review:** The original writing pass used Mapbox and QGIS documentation without independently executing the complete workflow. Practical verification was subsequently confirmed by the maintainer on 14 November 2026. No live account changes were made during the original writing pass.


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/mapping-and-spatial-analysis/mapbox-basemaps/README.md)
